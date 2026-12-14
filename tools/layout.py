"""Where each script.tsv line goes on screen.

SCREENS: table entry -> list of blocks. A block is (ids, slots, options):
  ids    script.tsv IDs flowing into the same slots, one paragraph each
  slots  (row, col, width); text sits on every other row
  opts   center: centre each line in its slot; vcenter: centre the used lines in the slots;
         gap: blank slot between paragraphs when there is room
         sfx: (text, bitmap) drawn from sfx.py instead of font letters; the slot gives its top left
Line breaks come from the balanced wrapper, a newline in Final, or BREAKS below.
"""

from sfx import CLANK

# Hand-set breaks (script.tsv Step 7 notes): the Final text with "\n" at the breaks
BREAKS = {'M2-02': 'Not if I can\nhelp it!!”',
          'M7-01': 'Billy…\nFrom here on\nit\'s dangerous…',   # 6/12/15 (Neon Parallax 2026-12-14)
          'M8-02': '“Heh heh heh.\nThere\'s no\nway you can\nbeat him.\nBefore you even get the\nchance, you\'ll be killed by\nyour own selves.”'}   # Neon Parallax 2026-12-14


def rows(first, last, col, width):
    return [(r, col, width) for r in range(first, last + 1, 2)]


def block(ids, slots, **opts):
    return (ids.split(), slots, opts)


SCREENS = {
    # opening, blank black pages
    61: [block('OP-01 OP-02 OP-03', rows(3, 27, 3, 26), gap=True, vcenter=True)],
    62: [block('OP-04', rows(3, 27, 4, 24), center=True, vcenter=True)],
    63: [block('OP-05', rows(3, 27, 2, 28), vcenter=True)],
    64: [block('OP-06', rows(3, 27, 4, 24), vcenter=True)],
    # missions
    74: [block('M1-01', rows(13, 17, 4, 24), center=True),
         block('M1-03', [(21, 2, 28), (23, 2, 28)], center=True)],   # row 21 = M1-02's old blank slot
    69: [block('M2-01 M2-02', rows(6, 16, 12, 18) + [(18, 2, 28)], gap=True),
         block('M2-03', [(22, 2, 28)], center=True)],
    59: [block('M3-01', [(6, 12, 12)]),
         block('M3-02', rows(13, 17, 3, 15)),
         block('M3-03', [(21, 14, 11)], sfx=('CLANK!', CLANK))],
    60: [block('M3-04', rows(7, 17, 2, 12)),
         block('M3-05', [(22, 2, 28), (24, 2, 28)], center=True)],
    68: [block('M4-01', rows(15, 19, 5, 23)),
         block('M4-02', [(22, 4, 26)], center=True)],
    67: [block('M5-01', rows(5, 9, 15, 14)),
         block('M5-02', rows(14, 20, 2, 28)),
         block('M5-03', [(24, 2, 28)], center=True)],
    66: [block('M6-01', rows(4, 6, 3, 14)),
         block('M6-02', rows(9, 11, 3, 14)),
         block('M6-03', [(22, 2, 28)], center=True)],
    78: [block('M7-01', rows(10, 16, 8, 16), center=True, vcenter=True)],
    79: [block('M7-02', rows(12, 14, 6, 22)),
         block('M7-03', [(18, 6, 18), (20, 6, 22), (22, 6, 22)]),   # blank row 16 between the speakers (Neon Parallax 12-13)
         block('M7-04', [(26, 6, 20)], center=True)],
    65: [block('M8-01', [(3, 16, 12)] + rows(5, 9, 16, 14)),
         block('M8-02', rows(11, 17, 2, 14) + rows(19, 23, 2, 28)),   # 7 lines (Neon Parallax 12-13)
         block('M8-03', [(26, 2, 28)], center=True)],
    80: [block('M9-01', rows(9, 15, 13, 15))],
    81: [block('M9-02', rows(12, 14, 17, 13)),
         block('M9-03', [(22, 2, 28)], center=True)],
    # final boss
    49: [block('M9-04', [(18, 2, 29)] + rows(20, 26, 2, 28))],
    70: [block('M9-05', rows(14, 20, 5, 24)),
         block('M9-06', [(23, 6, 24)], center=True)],
    71: [block('M9-07', rows(14, 20, 4, 26)),
         block('M9-08', [(23, 6, 18)], center=True)],
    72: [block('M9-09', [(14, 5, 24), (16, 5, 21), (18, 5, 19)]),
         block('M9-10', [(22, 6, 18)], center=True)],
    # ending
    50: [block('E-01', rows(5, 9, 9, 21)),
         block('E-02 E-03', rows(13, 27, 2, 28))],   # blank row 11 before E-02 (Neon Parallax 12-13); no room for a 2nd gap
    51: [block('E-04 E-05', rows(7, 11, 9, 21) + rows(13, 27, 2, 28), gap=True)],
    52: [block('E-06', [(9, 4, 12)]),
         block('E-07', rows(15, 23, 2, 28) + [(25, 2, 22)])],
    53: [block('E-08', rows(4, 10, 10, 20) + [(12, 2, 28)]),
         block('E-09', rows(15, 25, 2, 20))],
}

# 1P/2P variants of one line: screen -> (script ID, shared prefix, {who: rest of the line}).
# The line as written in script.tsv shows when both brothers are still in; textbuild.player_hook
# swaps in 'billy' when Jimmy is out (always in 1P) and 'jimmy' when Billy is out.
# Neon Parallax kept both variants, Billy and Jimmy (2026-12-12).
VARIANTS = {
    51: ('E-05', 'Farewell, ', {'billy': 'Billy Lee…”', 'jimmy': 'Jimmy Lee…”'}),
}
