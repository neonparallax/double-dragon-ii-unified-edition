"""Double Dragon II (NES/Famicom) cutscene screen streams: table, decoder, encoder.

All offsets are into the ROM *without* the 16-byte iNES header.

Screen table: bank 14, CPU $C9D8 (file $1C9D8), 10 bytes per screen:
  ptr lo, ptr hi, ?, ?, chr bank, 4 x 1K CHR banks for $1000-$1FFF, stream bank
  The stream is read through the PPU with 1K CHR bank `stream bank` at $1000, so its
  CHR address is stream_bank*$400 + ptr - $1000 (file $20000 + that).
  Cutscene screens are entries 49-83 (35 screens).

Stream format (6502 decoder at $CDC6, fixed bank). Writes go to PPU $2000+ (nametables + attributes).
  00 00        end
  00 2h ll     set PPU write address to $2hll
  00 hh ll     (hh not $2x) call a sub-stream at $hhll (CHR via PPU if < $8000, else CPU ROM), then continue
  01-3F v      repeat v, n times
  40|n ...     n literal bytes (n = 1..63)
  80|n k v     repeat v, n*k times
  C0|n k ...   the next n bytes, repeated k times
"""
import zlib

TABLE = 0x1C9D8
CUTSCENES = range(49, 84)


def entry(rom, i):
    o = TABLE + i * 10
    return rom[o:o + 10]


def stream_offset(rom, i):
    e = entry(rom, i)
    return 0x20000 + e[9] * 0x400 + (e[0] | e[1] << 8) - 0x1000


def decode(rom, start):
    """Decode a stream. Returns (ppu, end): ppu maps PPU address -> byte, end is the offset after
    the stream's 00 00 terminator. Sub-stream calls are followed."""
    ppu = {}
    st = {'addr': 0x2000}

    def run(p):
        def put(v):
            ppu[st['addr']] = v; st['addr'] += 1
        while True:
            b = rom[p]; p += 1
            if b == 0:
                c = rom[p]; p += 1
                if c == 0:
                    return p
                lo = rom[p]; p += 1
                if c & 0xF0 == 0x20:
                    st['addr'] = c << 8 | lo
                else:
                    a = c << 8 | lo
                    run(0x20000 + a if a < 0x8000 else None)  # CHR sub-streams only (none in cutscenes)
                continue
            n = b & 0x3F
            t = b & 0xC0
            if t == 0x00:
                v = rom[p]; p += 1
                for _ in range(n): put(v)
            elif t == 0x40:
                for v in rom[p:p + n]: put(v)
                p += n
            elif t == 0x80:
                k, v = rom[p], rom[p + 1]; p += 2
                for _ in range(n * k): put(v)
            else:
                k = rom[p]; p += 1
                seq = rom[p:p + n]; p += n
                for _ in range(k):
                    for v in seq: put(v)
    end = run(start)
    return ppu, end


def nametable(ppu, base=0x2000):
    """The 960-byte tile area + 64-byte attributes of one nametable as a list (missing bytes = None)."""
    return [ppu.get(base + i) for i in range(0x400)]


def encode_runs(data):
    """Encode a list of bytes (written from the current PPU address) with runs and literals.
    Runs of 3+ become repeat commands (126+ use the 80 command, 63*k, then the remainder).
    This is the encoder used for 1.0's edited screens."""
    out = bytearray()
    lit = []

    def flush():
        while lit:
            chunk = lit[:63]; del lit[:63]
            out.append(0x40 | len(chunk)); out.extend(chunk)
    i = 0
    while i < len(data):
        j = i
        while j < len(data) and data[j] == data[i]:
            j += 1
        n = j - i
        if n >= 3:
            flush()
            v = data[i]
            if n >= 126:
                k = min(n // 63, 255)
                out += bytes([0x80 | 63, k, v]); n -= 63 * k
            while n:
                m = min(n, 63)
                out += bytes([m, v]); n -= m
            i = j
        else:
            lit.extend(data[i:j]); i = j
    flush()
    return bytes(out)


def crc(b):
    return '%08X' % zlib.crc32(b)
