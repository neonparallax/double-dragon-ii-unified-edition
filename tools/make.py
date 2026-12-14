"""Build Double Dragon II: The Revenge – Unified Edition from the Japanese ROM.

    python3 make.py              # rebuild Release 1.0 and check its CRC (67F55B76)
    python3 make.py "Test 0.1"   # build the current version as a test build
    python3 make.py "Unified 1.0"          # the release: ROM + BPS in builds/Release 1.0 Unified/
    python3 make.py "Test 0.1" --install   # ...and copy it to the Pocket and NT Mini folders
    python3 make.py "Test 0.3" --practice  # also builds/DD2 Tests/: start on Mission 2-9 or the ending, plus JP controls
                                           # (with --install: into a "Double Dragon II Practice" subfolder)

Inputs (never committed): ../Source ROMs/
  Double Dragon II - The Revenge (Japan).nes        no header, CRC A66596D9 (base)
  Double Dragon II - The Revenge (USA) (Rev 1).nes  no header, CRC 8A640AEF (cutscene art + streams)
Output: builds/Double Dragon II (Famicom Translation <ver>).nes, headered (mapper 4, 128K PRG, 256K CHR;
Release 1.0 was 128K CHR).

Release 1.0 recipe (see the hack notes for the why):
  1. Japanese ROM + iNES header
  2. US cutscene tiles: CHR 1K banks $2C-$3F and $66-$71
  3. Screen table entries 49-83 ($C9D8, bank 14) and their 35 streams, copied from the US ROM
  4. Region checks set to US for the cutscene scripts: $FABE (intro), $F1D5/$F1DE (ending)
  5. Script fixes: edited screens are decoded, text overwritten, re-encoded in place
     (must fit in the US stream's bytes; leftover bytes are zero-filled)
"""
import sys, shutil, zlib
from pathlib import Path
import bps
import textbuild
from dd2stream import CUTSCENES, TABLE, stream_offset, decode, nametable, encode_runs

HERE = Path(__file__).resolve().parent
ROMS = HERE.parents[2]
SRC = HERE.parent / 'Source ROMs'
JP_ROM = SRC / 'Double Dragon II - The Revenge (Japan).nes'
US_ROM = SRC / 'Double Dragon II - The Revenge (USA) (Rev 1).nes'
JP_CRC, US_CRC = 'A66596D9', '8A640AEF'
HEADER = bytes.fromhex('4e45531a081040000000000000000000')   # mapper 4, 8x16K PRG, 16x8K CHR (1.0)
HEADER_256K = bytes.fromhex('4e45531a082040000000000000000000')  # mapper 4, 8x16K PRG, 32x8K CHR
GAME = 'Double Dragon II'
RELEASE_1_0_CRC = '67F55B76'
JP_HEADERED_CRC = '8CF69E4B'
DEVICES = [ROMS / 'Devices/Analogue Pocket/Assets/nes/common/0 Custom Hacks',
           ROMS / 'Devices/Analogue Nt Mini Noir/NES/0 Custom Hacks']

CHR = 0x20000
US_CHR_BANKS = list(range(0x2C, 0x40)) + list(range(0x66, 0x72))   # 1K banks
# Region flags: immediate operands that are #$00 (Japan) / #$80 (US). Only these three cutscene ones are flipped.
REGION_FLAGS = [0x1FABE,   # $FABE  LDA #$00 / BEQ  (intro list)
                0x1F1D5,   # $F1D5  LDX #$00 / BNE  (ending list)
                0x1F1DE]   # $F1DE  LDA #$00 / BNE  (ending list)

# US cutscene font (tile per character). ' is the closing quote/apostrophe tile F8;
# the raised apostrophe in contractions sits on the row above as F7 (comma tile).
FONT = {' ': 0x00, '-': 0xF4, '·': 0xF5, '.': 0xF6, ',': 0xF7, "'": 0xF8, '"': 0xF9, '!': 0xFA, '?': 0xFC}
FONT.update({chr(65 + i): 0xD0 + i for i in range(26)})
FONT.update({str(i): 0xEA + i for i in range(10)})

# Release 1.0 script fixes: (screen, row, column, text) overwrites on the US screens.
FIXES_1_0 = [
    (49, 25, 8,  " "),                          # final boss: drop raised apostrophe of LET'S
    (49, 26, 5,  "COME ON!' "),                 # "LET'S GO!" -> "COME ON!" (kakatte koi)
    (50,  9, 14, " BUT,"),                      # "OVER.BUT," -> "OVER. BUT,"
    (50, 19, 15, "O"),                          # "S0AR" (zero) -> "SOAR"
    (51,  9, 13, "EVIL WILL DIE"),              # "AND YOU WILL JOIN ME." -> "AND EVIL WILL DIE WITH ME."
    (51, 11, 9,  "WITH ME."),
    (51, 13, 10, ", DOUBLE DRAGONS···'"),       # "FAREWELL, DOUBLE DRAGONS..."
    (51, 15, 2,  "          "),                 # drop "HA,HA,HA!"
    (61, 21, 3,  "THEIR NAMES WERE      "),     # intro: "WHILE THEIR NAMES WERE" -> "THEIR NAMES WERE"
]


def load(path, crc):
    d = path.read_bytes()
    if d[:4] == b'NES\x1a':
        d = d[16:]
    got = '%08X' % zlib.crc32(d)
    if got != crc:
        sys.exit(f'{path.name}: CRC {got}, expected {crc} (unheadered)')
    return d


def text_tiles(s):
    return [FONT[c] for c in s]


def rewrite_screen(rom, screen, edits):
    """Apply (row, col, text) edits to one cutscene screen and re-encode it in place."""
    start = stream_offset(rom, screen)
    ppu, end = decode(rom, start)
    nt = nametable(ppu)
    assert None not in nt and len(ppu) == 0x400, f'screen {screen}: not a single full nametable'
    for row, col, text in edits:
        t = text_tiles(text)
        assert col + len(t) <= 32, f'screen {screen} row {row}: text runs past column 31'
        nt[row * 32 + col: row * 32 + col + len(t)] = t
    new = b'\x00\x20\x00' + encode_runs(nt) + b'\x00\x00'
    room = end - start
    if len(new) > room:
        sys.exit(f'screen {screen}: {len(new)} bytes, only {room} available')
    rom[start:end] = new + bytes(room - len(new))


def apply_fixes(rom, fixes):
    by_screen = {}
    for screen, row, col, text in fixes:
        by_screen.setdefault(screen, []).append((row, col, text))
    for screen, edits in by_screen.items():
        rewrite_screen(rom, screen, edits)


def build_1_0(jp, us):
    rom = bytearray(jp)
    for b in US_CHR_BANKS:
        o = CHR + b * 0x400
        rom[o:o + 0x400] = us[o:o + 0x400]
    for i in CUTSCENES:
        o = TABLE + i * 10
        rom[o:o + 10] = us[o:o + 10]
        s = stream_offset(us, i)
        e = decode(us, s)[1]
        rom[s:e] = us[s:e]
    for o in REGION_FLAGS:
        assert rom[o] == 0x00
        rom[o] = 0x80
    apply_fixes(rom, FIXES_1_0)
    return rom


def expand_chr(rom):
    """CHR ROM 128 KB -> 256 KB (decided 2026-12-10). The new upper half (1K banks $80-$FF) starts as a
    copy of the lower half, so the game behaves exactly as before even if it ever relied on bank
    numbers wrapping at 128. New tile sets and streams go into the upper half."""
    chr_ = rom[CHR:]
    assert len(chr_) == 0x20000
    return rom + chr_


# Marian's eye animation in the ending (screen 54): the routine at bank 13 $B127 writes two tiles
# vertically at PPU $2171 (row 11, col 17) from this table: [frame A top, bottom, frame B top, bottom].
# The Japanese code still pointed at the JP art's tiles; the US ROM has the same code with US tiles.
EYE_TABLE = 0x1B1A5


def fix_eyes(rom, us):
    assert rom[EYE_TABLE:EYE_TABLE + 4] == bytes.fromhex('6e7e6b7b')
    rom[EYE_TABLE:EYE_TABLE + 4] = us[EYE_TABLE:EYE_TABLE + 4]      # 6D 6E 7E 8E


SOUND_TICK = 0x1FFBC    # $FFBC-$FFD4: unused zeros before the vectors (E-05 hook follows at $FFD8)
LOAD_READ = 0x1CEAF     # $CEAF: the page decoder's read-next-byte, runs for every stream byte
LOAD_OFF = 0x1CD3C      # $CD3C JSR $C997, just after the loader turns rendering off ($CD37)
LOAD_WAIT = 0x1CDB7     # $CDB7 JSR $FCB0, the loader's last wait for vblank (that NMI skips sound)
WAIT_TICK = 0x1C00F     # $C00F-$C01C: zeros after the fixed bank's jump table
LOAD_WRITE = 0x1CEE0    # $CEE0: the decoder's write-one-tile routine (runs also inside long runs)
WRITE_TICK = 0x1FC01    # $FC01-$FC08: zeros after the 70/71/72 picker (no references)


def music_during_loads(rom):
    """The music froze on every page change: the page loader ($CD20) draws with NMI off, and its two
    $FCB0 waits get an NMI that skips the sound update. Both now run the update ($FC24) once a frame:
    the decoder when it sees the vblank flag, plus one update after each wait: the first just after
    rendering goes off (earlier, it would delay that write and show a strip of the old page for a
    frame), the second right after the last wait returns. Only the page loader changes; one frame per
    page change still has no update (the caller's code after $CD20 runs with NMI off). The main code
    runs the update itself, so there is no MMC3 bank-switch race."""
    assert rom[LOAD_READ:LOAD_READ + 4] == bytes.fromhex('a52ac980'), 'page decoder not as expected'
    assert rom[LOAD_WAIT:LOAD_WAIT + 3] == bytes.fromhex('20b0fc'), 'loader wait not as expected'
    assert rom[LOAD_OFF:LOAD_OFF + 3] == bytes.fromhex('2097c9'), 'loader not as expected'
    sound = 0xC000 + (SOUND_TICK - 0x1C000)
    code = bytes([0x8A, 0x48, 0x98, 0x48,    # sound: TXA / PHA / TYA / PHA (the update uses X and Y)
                  0x20, 0x24, 0xFC,          #   JSR $FC24 (sound update; saves and restores the PRG bank)
                  0x68, 0xA8, 0x68, 0xAA,    #   PLA / TAY / PLA / TAX
                  0x60])                     #   RTS
    load = bytes([0x2C, 0x02, 0x20,          # BIT $2002 (N = vblank; also resets the $2006 latch, and
                  0x10, 0x03,                #   $CEAF writes both address bytes next) / BPL +3
                  0x20, sound & 255, sound >> 8,   # JSR sound
                  0xA5, 0x2A, 0xC9, 0x80,    # LDA $2A / CMP #$80 (the instructions replaced)
                  0x60])
    wait = bytes([0x20, 0xB0, 0xFC,          # wait: JSR $FCB0 (wait for vblank, as before)
                  0x4C, sound & 255, sound >> 8,   #   JMP sound
                  0x48,                      # off: PHA (A = screen number for $C997)
                  0x20, sound & 255, sound >> 8,   #   JSR sound
                  0x68,                      #   PLA
                  0x4C, 0x97, 0xC9])         #   JMP $C997
    load_at = SOUND_TICK + len(code)
    for at, c in ((SOUND_TICK, code + load), (WAIT_TICK, wait)):
        assert not any(rom[at:at + len(c)]), f'{at:05X} space not free'
        rom[at:at + len(c)] = c
    assert load_at + len(load) <= 0x1FFD8 and WAIT_TICK + len(wait) <= 0x1C01F
    a = 0xC000 + (load_at - 0x1C000)
    rom[LOAD_READ:LOAD_READ + 4] = bytes([0x20, a & 255, a >> 8, 0xEA])      # JSR hook / NOP
    for at, to in ((LOAD_WAIT, WAIT_TICK), (LOAD_OFF, WAIT_TICK + 6)):
        a = 0xC000 + (to - 0x1C000)
        rom[at:at + 3] = bytes([0x20, a & 255, a >> 8])                    # JSR hook
    # Long runs of one tile (the near-empty Technos page) write for over a frame without reading a
    # stream byte, so the read hook missed vblank there (3 silent frames, Neon Parallax 2026-12-12): tick on writes too.
    assert rom[LOAD_WRITE:LOAD_WRITE + 4] == bytes.fromhex('a52c2903'), 'tile writer not as expected'
    a = 0xC000 + (load_at - 0x1C000)
    tick = bytes([0x20, a & 255, a >> 8,     # JSR load hook (vblank? -> sound; leaves LDA $2A / CMP #$80)
                  0xA5, 0x2C, 0x29, 0x03,    # LDA $2C / AND #$03 (the instructions replaced)
                  0x60])
    assert not any(rom[WRITE_TICK:WRITE_TICK + len(tick)]), 'write tick space not free'
    rom[WRITE_TICK:WRITE_TICK + len(tick)] = tick
    a = 0xC000 + (WRITE_TICK - 0x1C000)
    rom[LOAD_WRITE:LOAD_WRITE + 4] = bytes([0x20, a & 255, a >> 8, 0xEA])      # JSR tick / NOP


PAGE_CHECK = 0x1F206     # $F206 LDA $FC / CMP #$05 / BNE / JSR $B127: the ending loop's per-page hook (eyes)
LIGHT_HOOK = 0x1BE80     # bank 13 $BE80: zeros $BE45-$BFFE (bank 13 is at $A000 during the ending loop)
LIGHT_BASE = bytes.fromhex('0f3c3c3c0f3026160f3c3c3c0f3c3c17')   # screen 82's BG palette ($E638, id 44)
LIGHT_PALS = [LIGHT_BASE,                                                # 0: as drawn
              bytes.fromhex('0f3c3c3c0f3016060f3c3c3c0f3c3c07'),  # 1: embers (fire dips)
              bytes.fromhex('0f3c3c3c0f3036260f3c3c3c0f3c3c27'),  # 2: brighter
              bytes.fromhex('0f3c3c3c0f3030360f3c3c3c0f3c3c37'),  # 3: brightest fire
              bytes.fromhex('003c3c3c00303036003c3c3c003c3c37'),  # 4: peak: background lifts to dark grey
              bytes.fromhex('0f1c1c1c0f1016160f1c1c1c0f1c1c17'),  # 5: dimmed: the game's fade at ceiling $20
              bytes.fromhex('0f0c0c0c0f0006060f0c0c0c0f0c0c07')]  # 6: darker: ceiling $10 (held to the page end)
# The game's fade-out ($FB66 A=1 -> $D714) clamps the stored palette to a ceiling $0640 ($30, $20, $10, 0, two
# frames each). ($30 looks the same as drawn: $20 and $30 are both near-white.) On the last step ($FF = 1) the hook sets $0640 = $10, so page 0's fade-out carries on from level 6.
# Sound $53 (requested just before page 0; frames from the request): impact 0, rumbles (noise) at 18, 29, 40,
# rising tone 35-77 (square volume 13 at 72-77), fades by 115, noise trails to ~140. The screen's fade-in ends
# at 15; page 0 ends at ~200 (the game's own fade-out). The hook's level for step k ($FF = $3C - k, one step per
# 3 frames) shows at frame 22 + 3k (cynes, `Ω Research/light_probe.py`). Fire flares on the rumbles, flickers up
# the tone to the peak, falls back, then the whole screen dims toward black for his last words (Neon Parallax 2026-12-13:
# 0.9's white flash too jarring and the image lingered). Step 0 stays 0 so the fade-in is untouched.
LIGHT_STEPS = [0,                       # k=0 (frames 0-21: fade-in)
               3, 1, 3, 0, 1, 3, 2,     # 25-43: flares on the rumbles (25, 31, 40)
               2, 1, 2, 3, 2, 3, 2, 3, 3, 4,   # 46-73: fire flickers up the tone, then the background lifts
               4, 4, 4,                 # 76-82: peak (no white flash)
               3, 3, 3, 2, 3, 2, 1, 2, 1,      # 85-109: background falls, the fire flickers down with the tone
               0, 0, 0,                 # 112-118: as drawn
               ] + [5] * 15 + [6] * 12  # 121-163 dimmed, 166-199 darker, then the game's fade-out to black
# Only the fire colours flicker; the background (level 4) rises and falls once, so the screen never flashes.


def boss_light(rom):
    """Screen 82 (the boss collapsing in a column of light, first ending page): the fire flares on sound
    $53's rumbles, flickers up its rising tone to the peak, flickers back down, then the screen dims toward black and the page's fade-out continues from there. The ending loop's page check at $F206 now calls a hook in bank 13: page 5
    still goes to the eye animation ($B127), page 0 queues a new BG palette ($04B1 queue, the same entry
    the fade-in writes) whenever the level for this $FF differs from the previous step's. Ending only."""
    assert rom[PAGE_CHECK:PAGE_CHECK + 9] == bytes.fromhex('a5fcc905d0032027b1'), 'page check not as expected'
    h = 0xA000 + (LIGHT_HOOK - 0x1A000)
    pals, lvl = h + 0x59, h + 0x59 + 16 * len(LIGHT_PALS)
    assert LIGHT_STEPS[0] == 0 and max(LIGHT_STEPS) < len(LIGHT_PALS) and len(LIGHT_STEPS) <= 0x3C
    levels = bytearray(0x3E)              # by $FF; $3C (the fade-in) and $3D (before it) stay 0
    for k, v in enumerate(LIGHT_STEPS): levels[0x3C - k] = v
    w = lambda a: [a & 255, a >> 8]
    code = bytes([0xA5, 0xFC,                    # LDA $FC (ending page)
                  0xF0, 0x08,                    # BEQ light
                  0xC9, 0x05,                    # CMP #$05
                  0xD0, 0x03,                    # BNE done
                  0x4C, 0x27, 0xB1,              # JMP $B127 (eye animation, as before)
                  0x60,                          # done: RTS
                  0xA5, 0xFF,                    # light: LDA $FF
                  0xC9, 0x01,                    # CMP #$01 (last step)
                  0xD0, 0x05,                    # BNE go
                  0xA9, 0x10, 0x8D, 0x40, 0x06,  # LDA #$10 / STA $0640 (fade-out starts at ceiling $10)
                  0xA6, 0xFF,                    # go: LDX $FF
                  0xBD, *w(lvl),                 # LDA levels,X
                  0xDD, *w(lvl + 1),             # CMP levels+1,X (the previous step's level)
                  0xF0, 0xEA,                    # BEQ done
                  0x48,                          # PHA
                  0xA9, 0x14,                    # LDA #$14 (20 bytes)
                  0x20, 0xE6, 0xE2,              # JSR $E2E6 (room in the queue?)
                  0x68,                          # PLA
                  0xB0, 0xE1,                    # BCS done
                  0x0A, 0x0A, 0x0A, 0x0A, 0xA8,  # ASL x4 / TAY (level * 16)
                  0xAE, 0xBC, 0x05,              # LDX $05BC (queue end)
                  0xA9, 0x3F, 0x9D, 0xB1, 0x04, 0xE8,   # 3F 00 00 10: PPU $3F00, 16 bytes
                  0xA9, 0x00, 0x9D, 0xB1, 0x04, 0xE8,
                  0x9D, 0xB1, 0x04, 0xE8,
                  0xA9, 0x10, 0x9D, 0xB1, 0x04, 0xE8,
                  0xB9, *w(pals),                # loop: LDA pals,Y
                  0x9D, 0xB1, 0x04,              # STA $04B1,X
                  0xE8, 0xC8, 0x98,              # INX / INY / TYA
                  0x29, 0x0F,                    # AND #$0F
                  0xD0, 0xF3,                    # BNE loop
                  0x8E, 0xBC, 0x05,              # STX $05BC
                  0x60])                         # RTS
    assert len(code) == 0x59
    blob = code + b''.join(LIGHT_PALS) + bytes(levels)
    assert not any(rom[LIGHT_HOOK:LIGHT_HOOK + len(blob)]) and LIGHT_HOOK + len(blob) < 0x1BFFF
    assert rom[0x1C000 + 0xE638 - 0xC000:][:16] == LIGHT_BASE
    rom[LIGHT_HOOK:LIGHT_HOOK + len(blob)] = blob
    rom[PAGE_CHECK:PAGE_CHECK + 9] = bytes([0x20, *w(h)]) + bytes([0xEA] * 6)   # JSR hook / NOPs


def build_current(jp, us, report=False):
    """The version in progress: 1.0 with CHR expanded to 256 KB, the eye fix and the new script."""
    base = build_1_0(jp, us)
    rom = build_1_0(jp, us)
    fix_eyes(rom, us)
    rom = expand_chr(rom)
    lines, banks, stream_bytes = textbuild.insert(rom, CHR, base)
    music_during_loads(rom)
    boss_light(rom)
    if report:
        print('fit: screen, lines used / available')
        for screen, ids, used, room in lines:
            print(f'  {screen} {ids:18} {used}/{room}' + ('  full' if used == room and room > 1 else ''))
        print(f'{banks} of {len(textbuild.TILE_BANKS)} tile banks, {stream_bytes} stream bytes of '
              f'{0x1000 * len(textbuild.STREAM_WINDOWS)}')
    return rom


# Practice builds (US Game Genie codes, same bytes in the Japanese ROM).
START_STAGE = 0x1EE32          # LDA #$00 / STA $0422 at $EE31: the operand ($EE32) is the start stage
# Mission starts = stages with a cutscene list (counts at $FBAD) = continue points (table $959E in bank 12).
# The GG list's 09 for M7 starts partway through it.
PRACTICE = {'M2': 0x01, 'M3': 0x02, 'M4': 0x03, 'M5': 0x05, 'M6': 0x06, 'M7': 0x07, 'M8': 0x0C,
            'M9': 0x0D, 'Ending': 0x0E, 'Ending Only': 0x0E}
# 'Ending' = stage E with its cutscenes: final boss scenes, the fight, then the ending. 'Ending Only' = straight
# to the ending, as if the final boss just died (Neon Parallax, 2026-12-12).
TEST_DIR = 'DD2 Tests'      # subfolder in each device folder and in builds/; short names (Neon Parallax, 2026-12-13)
CONTROLS = ['M3', 'Ending Only']
# A new game runs the opening ($FA91, stage still 0) and only then sets the start stage ($EE28), so a
# practice start skipped the mission's own cutscenes. The stub sets the stage first and calls the
# mission-start entry $FA97 instead (plays the $FBBD list for that stage). Practice builds only: it sits in
# the 13 zeros at $EB43, after a 32-byte table at $EB23 (read by $E822, index not bounded by us).
NEW_GAME_CALL = 0x1ED7C        # JSR $FA91 in the new-game code
SETUP_CALL = 0x1ED85           # JSR $EE28 (stage setup) right after it
PRACTICE_STUB = 0x1EB43        # JSR $EE28 / JMP $FA97
# $EE28 (stage from START_STAGE, lives: Billy $0432 = 4, Jimmy $0433 = 4 in 2P) must run before the cutscenes:
# without it the lives were 0 and the 70/71/72 picker ($FBEB) always chose 72 (Jimmy alone). Neon Parallax, 2026-12-12.
ENEMIES_FALL = 0x13137         # (not used since 2026-12-12; Neon Parallax enters it on the NT Mini) bank 9: LDA ($29),Y -> LDA #$27 (enemies fall off when they attack)


def practice(rom, mission):
    """Start on a mission (or the ending), with that mission's own cutscenes."""
    rom = bytearray(rom)
    assert rom[START_STAGE - 1:START_STAGE + 1] == b'\xa9\x00', 'start-stage code moved'
    rom[START_STAGE] = PRACTICE[mission]
    at = PRACTICE_STUB
    assert rom[NEW_GAME_CALL:NEW_GAME_CALL + 3] == b'\x20\x91\xfa' and not any(rom[at:at + 13])
    if mission == 'Ending Only':
        # No opening (the $FA91 call goes to the stub's RTS); the stage setup call at $ED85 runs $EE28 (which
        # clears $35 bit 0) and then sets bit 0 = boss beaten, so the main loop ($EDF8) runs the ending.
        assert rom[SETUP_CALL:SETUP_CALL + 3] == b'\x20\x28\xee'
        stub = bytes([0x20, 0x28, 0xEE, 0xA5, 0x35, 0x09, 0x01, 0x85, 0x35, 0x60])   # JSR $EE28 / LDA $35 / ORA #1 / STA $35 / RTS
        rom[at:at + len(stub)] = stub
        rom[SETUP_CALL + 1:SETUP_CALL + 3] = b'\x43\xeb'      # JSR $EB43
        rom[NEW_GAME_CALL + 1:NEW_GAME_CALL + 3] = b'\x4c\xeb'    # JSR $EB4C (RTS)
        return rom
    stub = bytes([0x20, 0x28, 0xEE, 0x4C, 0x97, 0xFA])   # JSR $EE28 / JMP $FA97 ($EE28 reads START_STAGE)
    rom[at:at + len(stub)] = stub
    rom[NEW_GAME_CALL + 1:NEW_GAME_CALL + 3] = b'\x43\xeb'      # JSR $EB43
    return rom


def make_patch(base, rom, path):
    """One BPS for the HEADERED Japanese ROM; checked by applying it, and that it refuses other ROMs."""
    assert '%08X' % zlib.crc32(base) == JP_HEADERED_CRC
    patch = bps.make_any(base, rom)
    assert bps.apply(base, patch) == rom
    for wrong in (base[16:], base[:-1] + bytes([base[-1] ^ 1])):
        try:
            bps.apply(wrong, patch)
        except AssertionError:
            continue
        sys.exit('patch accepted the wrong ROM')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(patch)
    print(f'{zlib.crc32(patch):08X}  {path.name} ({len(patch)} bytes; applies, refuses other ROMs)')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    jp, us = load(JP_ROM, JP_CRC), load(US_ROM, US_CRC)

    rom10 = HEADER + build_1_0(jp, us)
    crc10 = '%08X' % zlib.crc32(rom10)
    print(f'{crc10}  Release 1.0 rebuild', 'OK' if crc10 == RELEASE_1_0_CRC else f'MISMATCH (expected {RELEASE_1_0_CRC})')
    if crc10 != RELEASE_1_0_CRC:
        sys.exit(1)
    if not args:
        return

    ver = args[0]
    rom = HEADER_256K + build_current(jp, us, report=True)
    release = ver.startswith('Unified ')
    fn = f'{GAME} ({ver}).nes' if release else f'{GAME} (Famicom Translation {ver}).nes'
    out = HERE / 'builds'
    out.mkdir(exist_ok=True)
    (out / fn).write_bytes(rom)
    print(f'{zlib.crc32(rom):08X}  builds/{fn}')
    if release:
        make_patch(HEADER + jp, rom, out / f'Release {ver.split()[1]} Unified' / f'{GAME} - {ver}.bps')
    if '--practice' in sys.argv:
        tdir = out / TEST_DIR
        tdir.mkdir(exist_ok=True)
        short = ver.replace('Test ', '')
        builds = [(f'DD2 {short} {m}.nes', HEADER_256K + practice(rom[16:], m)) for m in PRACTICE]
        # Controls: the unmodified Japanese game with the same start, to compare on hardware (Neon Parallax, 2026-12-13)
        builds += [(f'DD2 JP {m}.nes', HEADER + practice(jp, m)) for m in CONTROLS]
        for tfn, pr in builds:
            (tdir / tfn).write_bytes(pr)
            print(f'{zlib.crc32(pr):08X}  builds/{TEST_DIR}/{tfn}')
    if '--install' in sys.argv:
        for d in DEVICES:
            if not d.is_dir():
                print('missing device folder:', d); continue
            shutil.copy2(out / fn, d / fn)
            print('installed ->', d.relative_to(ROMS))
            if '--practice' in sys.argv:
                td = d / TEST_DIR
                td.mkdir(exist_ok=True)
                for tfn, _ in builds:
                    f = tdir / tfn
                    shutil.copy2(f, td / tfn)
                    ok = zlib.crc32((td / tfn).read_bytes()) == zlib.crc32(f.read_bytes())
                    print('  ', 'OK ' if ok else 'CRC MISMATCH', td.relative_to(ROMS) / tfn)

if __name__ == '__main__':
    main()
