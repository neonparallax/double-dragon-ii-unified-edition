"""Put script/script.tsv into the cutscene screens (needs CHR already expanded to 256 KB).

Per text screen: the old text is cleared, the script is wrapped into the slots of layout.py, the glyphs it
needs are placed in tile numbers the art doesn't use (in copies of the 1K CHR banks, in upper CHR), and
the screen is re-encoded into a new stream window in upper CHR. Table bytes 5-9 and the pointer are updated.

Upper CHR used (1K banks). They mirror cutscene-only lower banks, see CLAUDE.md:
  $AC-$BF, $E6-$F1  tile banks     $F4-$FF  stream windows (4 KB each)
"""
import csv
from functools import lru_cache
from pathlib import Path
from dd2stream import TABLE, stream_offset, decode, nametable, encode_runs
from font import glyphs
from layout import SCREENS, BREAKS, VARIANTS

SCRIPT = Path(__file__).resolve().parent / 'script' / 'script.tsv'
TILE_BANKS = list(range(0xAC, 0xC0)) + list(range(0xE6, 0xF2))
STREAM_WINDOWS = [0xF4, 0xF8, 0xFC]


def load_script():
    with open(SCRIPT, encoding='utf-8', newline='') as f:
        text = {r['ID']: r['Final'] for r in csv.DictReader(f, delimiter='\t')}
    for i, t in BREAKS.items():
        assert t.replace('\n', ' ') == text[i].replace('\n', ' '), f'{i}: BREAKS no longer matches the script'
        text[i] = t
    return {i: '' if t == '[no text]' else t for i, t in text.items()}


def wrap(paras, slots, gap):
    """Fill slots with the paragraphs. Fewest lines, then the most even right edge.
    Returns [(slot index, line)] or None if it doesn't fit."""
    words = []            # (word, starts a new paragraph, starts a forced new line)
    for p in paras:
        p = p.replace(' ?', '\xa0?').replace(' !', '\xa0!')   # "… ?" never breaks before the ? or !
        for n, hard in enumerate(p.split('\n')):
            for k, w in enumerate(hard.split()):
                words.append((w, k == 0 and n == 0 and bool(words), k == 0))

    @lru_cache(None)
    def best(i, s):
        if i == len(words):
            return 0, ()
        if words[i][1] and gap:
            s += 1
        if s >= len(slots):
            return None
        width, out, line = slots[s][2], None, ''
        for j in range(i, len(words)):
            if j > i and words[j][2]:
                break
            line = (line + ' ' + words[j][0]).strip()
            if len(line) > width:
                break
            rest = best(j + 1, s + 1)
            if rest is None:
                continue
            end = j + 1 == len(words) or words[j + 1][2]   # last line of a paragraph / forced break
            slack = width - len(line)
            if end:     # short last lines are fine, a lone word carried over is not
                last = 200 if i == j and not words[i][2] else max(0, 8 - len(line)) ** 2
            cost = 1000 + rest[0] + (last if end else slack ** 2)
            if out is None or cost < out[0]:
                out = cost, ((s, line),) + rest[1]
        return out

    r = best(0, 0)
    return None if r is None else [(k, line.replace('\xa0', ' ')) for k, line in r[1]]


def place(screen, blocks, script):
    """[(row, col, line)] for one screen, plus report entries."""
    out, report, art = [], [], []
    for ids, slots, opt in blocks:
        paras = [script[i] for i in ids if script[i]]
        if 'sfx' in opt:
            text, bitmap = opt['sfx']
            assert paras == [text], f'{ids}: the lettering says {text!r}, the script {paras}'
            art.append((slots[0][0], slots[0][1], bitmap))
            report.append((screen, ' '.join(ids), (len(bitmap) + 7) // 8, (len(bitmap) + 7) // 8))
            continue
        lines = wrap(tuple(paras), slots, True) if opt.get('gap') else None
        if lines is None:
            lines = wrap(tuple(paras), slots, False)
        if lines is None:
            raise SystemExit(f'screen {screen} {" ".join(ids)}: does not fit its {len(slots)} lines')
        used = lines[-1][0] + 1 if lines else 0
        shift = (len(slots) - used) // 2 if opt.get('vcenter') else 0
        for s, line in lines:
            row, col, width = slots[s + shift]
            if opt.get('center'):
                col += (width - len(line)) // 2
            out.append((row, col, line))
        report.append((screen, ' '.join(ids), used, len(slots)))
    return out, report, art


def cut_tiles(bitmap):
    """[(row, col, 8 bit rows)] for the non-blank 8x8 cells of a '#'/'.' picture."""
    w = (max(map(len, bitmap)) + 7) // 8 * 8
    rows = [r.ljust(w, '.') for r in bitmap]
    rows += ['.' * w] * (-len(rows) % 8)
    out = []
    for y in range(0, len(rows), 8):
        for x in range(0, w, 8):
            cell = tuple(rows[y + n][x:x + 8] for n in range(8))
            if any('#' in r for r in cell):
                out.append((y // 8, x // 8, cell))
    return out


def palette(nt, row, col):
    a = nt[960 + row // 4 * 8 + col // 4]
    return a >> ((row % 4 // 2) * 4 + (col % 4 // 2) * 2) & 3


def clear_text(nt):
    """Blank the US text: font tiles D0-FC on rows that hold letters, and raised apostrophes.
    Returns the set of cleared cells."""
    cells = set()
    for row in range(30):
        seg = range(row * 32, row * 32 + 32)
        font = [k for k in seg if 0xD0 <= nt[k] <= 0xFC]
        if sum(nt[k] <= 0xF3 for k in font) >= 2 or len(font) >= 3:
            cells.update(font)
            if row:
                cells.update(k - 32 for k in seg if nt[k - 32] in (0xF7, 0xFB))
    for k in cells:
        nt[k] = 0
    return cells


def repaint(nt, row, col, pal):
    """Give the 16x16 attribute square around a cell the text palette, if nothing is drawn in it
    (tile 0 looks the same in every palette). Returns the cell's palette afterwards."""
    r, c = row & ~1, col & ~1
    if all(nt[y * 32 + x] == 0 for y in (r, r + 1) for x in (c, c + 1)):
        a = 960 + row // 4 * 8 + col // 4
        shift = (row % 4 // 2) * 4 + (col % 4 // 2) * 2
        nt[a] = nt[a] & ~(3 << shift) | pal << shift
    return palette(nt, row, col)


def tile_offset(rom, chr_start, banks, t):
    return chr_start + banks[t >> 6] * 0x400 + (t & 63) * 16


HOOK_CALL = 0x1CD83   # $CD83 in the cutscene loader: INY / LDA ($29),Y, then STA $049F (4th BG bank)
HOOK = 0x1FFD8        # $FFD8-$FFF5: unused zeros before the vectors ($FFF6 is read by the game; keep it)


def player_hook(rom, both, alt):
    """On the screen whose 4th bank is `both`: Billy alone ($0433 = 0) or Jimmy alone ($0432 = 0)
    gets that variant bank instead. Same test as the game's 70/71/72 picker at $FBEB."""
    assert rom[HOOK_CALL:HOOK_CALL + 6] == bytes.fromhex('c8b1298d9f04'), 'cutscene loader not as expected'
    code = bytes([0xC8, 0xB1, 0x29,          # INY / LDA ($29),Y
                  0xC9, both, 0xD0, 0x12,    # CMP #both / BNE done
                  0xAD, 0x32, 0x04, 0xF0, 0x08,   # LDA $0432 / BEQ jimmy
                  0xAD, 0x33, 0x04, 0xD0, 0x06,   # LDA $0433 / BNE keep
                  0xA9, alt['billy'], 0x60,       # LDA #billy / RTS
                  0xA9, alt['jimmy'], 0x60,       # jimmy: LDA #jimmy / RTS
                  0xA9, both,                     # keep: LDA #both
                  0x60])                          # done: RTS
    assert len(code) <= 30 and not any(rom[HOOK:HOOK + len(code)]), 'hook space not free'
    rom[HOOK:HOOK + len(code)] = code
    rom[HOOK_CALL:HOOK_CALL + 3] = bytes([0x20, HOOK & 0xFF, 0xFF])   # JSR $FFD8


def insert(rom, chr_start, us_rom):
    """rom: headerless, CHR already 256 KB. us_rom: the 1.0 build (font source). Returns report data."""
    script = load_script()
    font = glyphs(us_rom, chr_start)
    free_banks = list(TILE_BANKS)
    made = {}                     # bank contents -> new bank number
    windows = [bytearray() for _ in STREAM_WINDOWS]
    report, shown, stream_bytes, clashes = [], set(), 0, []

    for screen, blocks in SCREENS.items():
        o = TABLE + screen * 10
        banks = list(rom[o + 5:o + 9])
        nt = nametable(decode(rom, stream_offset(rom, screen))[0])
        old_nt = list(nt)
        old = clear_text(nt)
        assert old, f'screen {screen}: no text found'
        k0 = min(k for k in old if 0xD0 <= old_nt[k] <= 0xE9)
        text_pal = palette(nt, k0 // 32, k0 % 32)
        # colour index of the US letters in this screen's font bank (1 or 2)
        a = tile_offset(rom, chr_start, banks, 0xD0)
        ink = 1 if any(rom[a:a + 8]) else 2

        lines, rep, pictures = place(screen, blocks, script)
        report += rep
        shown.update(i for ids, _, _ in blocks for i in ids)
        chars = sorted({c for _, _, line in lines for c in line} - {' '})
        missing = [c for c in chars if c not in font]
        assert not missing, f'screen {screen}: no glyph for {missing}'

        art = set(nt[:960])
        spare = [t for t in list(range(0xC0, 0x100)) + list(range(0xBF, 0, -1)) if t not in art]
        cells = [(row + y, col + x, cell) for row, col, bitmap in pictures for y, x, cell in cut_tiles(bitmap)]
        keys = chars + sorted({cell for _, _, cell in cells})       # characters and picture cells
        assert len(spare) >= len(keys), f'screen {screen}: {len(keys)} tiles needed, {len(spare)} spare'
        # 1P/2P variant (layout.VARIANTS): every cell after the shared prefix gets its own tile in
        # the 4th bank (tiles $C0-$FF), so swapping that one bank changes the words
        var = VARIANTS.get(screen)
        vcells = []
        if var:
            vid, prefix, alts = var
            vline = next((r, c, line) for r, c, line in lines if line.startswith(prefix))
            tail = vline[2][len(prefix):]
            width = max(len(tail), *map(len, alts.values()))
            assert vline[1] + len(vline[2]) - len(tail) + width <= 31, f'screen {screen}: variant too wide'
            vcells = [('pos', n) for n in range(width)]
            keys = vcells + keys
        assert len(spare) >= len(keys), f'screen {screen}: {len(keys)} tiles needed, {len(spare)} spare'
        tile = dict(zip(keys, spare))
        tile[' '] = 0
        assert all(tile[k] >= 0xC0 for k in vcells), f'screen {screen}: variant tiles spill out of bank 4'

        data = {}
        def put(d, t, shape):
            bits = bytes(int(row.replace('#', '1').replace('.', '0'), 2) for row in shape) if shape else bytes(8)
            d[(t & 63) * 16:(t & 63) * 16 + 16] = (bits + bytes(8)) if ink == 1 else (bytes(8) + bits)

        def letter(text, n):
            c = text[n] if n < len(text) else ' '
            assert c == ' ' or c in font, f'screen {screen}: no glyph for {c!r}'
            return None if c == ' ' else font[c]

        for c in keys:
            t = tile[c]
            shape = letter(tail, c[1]) if c in vcells else c if isinstance(c, tuple) else font[c]
            d = data.setdefault(t >> 6, bytearray(rom[chr_start + banks[t >> 6] * 0x400:][:0x400]))
            put(d, t, shape)
        if var:
            data.setdefault(3, bytearray(rom[chr_start + banks[3] * 0x400:][:0x400]))
            alt_data = {}
            for name, text in alts.items():
                d = bytearray(data[3])
                for k in vcells:
                    put(d, tile[k], letter(text, k[1]))
                alt_data[name] = bytes(d)
        for slot, d in data.items():
            d = bytes(d)
            if d not in made:
                made[d] = free_banks.pop(0)
                rom[chr_start + made[d] * 0x400:chr_start + made[d] * 0x400 + 0x400] = d
            rom[o + 5 + slot] = made[d]
        if var:
            alt_banks = {}
            for name, d in alt_data.items():
                alt_banks[name] = free_banks.pop(0)
                rom[chr_start + alt_banks[name] * 0x400:chr_start + alt_banks[name] * 0x400 + 0x400] = d
            player_hook(rom, rom[o + 8], alt_banks)

        for row, col, line in lines:      # before any letter is written, so the squares are still empty
            for n in range(len(line)):
                if col + n < 32 and nt[row * 32 + col + n] == 0:
                    repaint(nt, row, col + n, text_pal)
        for row, col, cell in cells:
            empty = nt[row * 32 + col] == 0 and col <= 30
            if not (empty and repaint(nt, row, col, text_pal) == text_pal):
                clashes.append(f'screen {screen} row {row} col {col}: lettering overlaps art or another palette')
                continue
            nt[row * 32 + col] = tile[cell]
        for row, col, line in lines:
            bad = [col + n for n, c in enumerate(line) if c != ' ' and not (
                1 <= col + n <= 30 and nt[row * 32 + col + n] == 0 and palette(nt, row, col + n) == text_pal)]
            if bad:
                clashes.append(f'screen {screen} row {row} col {col}-{col + len(line) - 1}, bad cols {bad}: {line!r}')
                continue
            for n, c in enumerate(line):
                if c != ' ':
                    nt[row * 32 + col + n] = tile[c]
            if var and (row, col, line) == vline:
                start = col + len(prefix)
                for k in vcells:
                    if nt[row * 32 + start + k[1]] != 0 and k[1] >= len(tail):
                        clashes.append(f'screen {screen} row {row}: variant cell {start + k[1]} not empty')
                    nt[row * 32 + start + k[1]] = tile[k]

        stream = b'\x00\x20\x00' + encode_runs(nt) + b'\x00\x00'
        stream_bytes += len(stream)
        for bank, win in zip(STREAM_WINDOWS, windows):
            if len(win) + len(stream) <= 0x1000:
                break
        else:
            raise SystemExit('out of stream space')
        ptr = 0x1000 + len(win)
        win += stream
        rom[o], rom[o + 1], rom[o + 9] = ptr & 0xFF, ptr >> 8, bank
        at = stream_offset(rom, screen)
        rom[at:at + len(stream)] = stream
        assert nametable(decode(rom, stream_offset(rom, screen))[0]) == nt

    if clashes:
        raise SystemExit('text overlaps art or another palette:\n' + '\n'.join(clashes))
    unused = [i for i, t in script.items() if t and i not in shown]
    assert not unused, f'script lines with no place on screen: {unused}'
    return report, len(TILE_BANKS) - len(free_banks), stream_bytes
