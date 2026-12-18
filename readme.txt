Double Dragon II: The Revenge – Unified Edition (version 1.1)
by Neon Parallax

Both versions of Double Dragon II, in one game. Unified Edition pairs the Famicom original's gameplay with the US release's cutscene art, then goes further with a faithful new translation, cutscenes that unfold line by line, menu fixes, fixed ending audio and a new final-boss defeat animation. An optional Expanded Audio patch adds bass lines and keeps sound effects from cutting the music, for systems that play MMC5 audio.

The base is the Japanese Famicom Double Dragon II, and its gameplay is untouched.

WHAT CHANGES

- Cutscene art from both versions. Most screens use the more detailed artwork of the US release. Two use the Famicom art: the Mission 1 card's eye banner, whose orange sides fade away to leave the face, and the Mission 3 skyline, which gains the spire from the US picture and a few twinkling windows.

- A faithful new translation. The English script was written fresh from the Japanese, in mixed-case lettering. Where the US version took liberties, the story beats are back: the feud between the two fighting schools, who killed Marian, the final boss's reason for the fight and his farewell, and an ending that leaves the angel to the imagination.

- Cutscenes that unfold. Lines appear one after another as each scene plays out, and the mission title comes last. Each page lasts about as long as its text takes to read, and pages that end on a mission title wait for a button press. A or B moves on one step; Start skips the rest of a mission's cutscene. The ending plays at its original pace, timed to its music.

- "CLUNK!" Mission 3's sound word, as Billy and Jimmy grab the escaping helicopter. The Japanese game has a hard-grab sound there, the US version spelled out "G·R·A·S·P", and 1.0 used "CLANK!". "CLANK!" suggests metal on metal, which is not what a grab is, so 1.1 uses "CLUNK!": a lower, duller word, redrawn in new lettering and paired with one of the game's own low impact sounds.

- Menus. The mode menu carries the US heading "DOUBLE DRAGON II: THE REVENGE", sits centered, and describes the two-player modes: in Play A the players can't hit each other, in Play B they can. The continue screen after a Game Over offers "CONTINUE" and "NEW GAME", with a heart cursor. 1.0 showed "START" there, with a "?" where the heart belongs; "START" next to "CONTINUE" did not say what it would start, and "NEW GAME" says it starts the game over.

- Fixed ending audio. The music no longer stalls while cutscene pages load.

- A new final-boss defeat animation. The column of light around the fallen boss flares and flickers with the sound, then fades.

WHAT STAYS THE SAME

Gameplay, difficulty, enemy balance and the title screen are the Japanese ones.

WHY START FROM THE JAPANESE GAME

For players who know only the US release, the Famicom version plays differently in a few ways that matter. Its skill levels each cover the whole game: "Easy", "Normal" and "Difficult" all play all nine missions through to the full ending. In the US version, the lower skill levels end early, at Mission 3 and Mission 8, and only the top setting reaches Mission 9.

The settings also change the game itself. In Mission 6, for example, the disappearing platforms vary with the skill level, where the US version always shows one platform at a time. Nothing is sacrificed in challenge: "Difficult" has more aggressive enemies with more health than the US top setting. Continues are on by default, where the US version asks for a cheat code at the Game Over screen.

Unified Edition keeps that game and brings the US cutscene art and a faithful English story to it.

EXPANDED AUDIO (OPTIONAL, MMC5)

A second, optional patch is a complete version of Unified 1.1, used instead of the main patch on the same ROM. It moves the game to the MMC5 mapper and uses its two extra sound channels:

- Sound effects that took over the music's pulse channels now play on the MMC5 channels, so the music keeps playing under them. Effects on the noise channel still drop the drums briefly, as in the original, and the short jingles still take over the music on purpose.
- Bass lines. The game's own bass is doubled on an extra channel, mostly an octave lower, for more weight. The tunes are not changed.

Expanded Audio needs a system or emulator that plays MMC5 expansion audio. Where that audio isn't heard (an unmodified NES, or a cart that runs MMC5 without its sound, such as the PowerPak), the moved effects and the bass go silent, and the game sounds worse than with the main patch. If in doubt, use the main patch.

LIBERTIES TAKEN
- "MISSION 9: FATED SHOWDOWN": the Japanese title says only "Showdown". "Fated" is added emphasis.
- "You'll be killed by your own selves" (before Mission 8): a literal rendering, kept because it foreshadows
  the Mission 8 Illusion stage.

HOW TO APPLY
Main patch: Double Dragon II - Unified 1.1.bps  (BPS: Floating IPS, RomPatcher.js)
ROM:   Double Dragon II - The Revenge (Japan), WITH a 16-byte iNES header
  With header    CRC32 8CF69E4B   SHA-1 84E9953AEFEF23EC33766314AF01C4B3C0E84B66
  Without header CRC32 A66596D9   SHA-1 3CC786F4B1B1E884354106793CE0A1159796C3D3
If your ROM has no header (No-Intro file, A66596D9), add this to the front first:
  4E 45 53 1A 08 10 40 00 00 00 00 00 00 00 00 00
Result CRC32 392E5B95   SHA-1 9756794A432C25453255A2DF47F9294CE876ADAC
The result is MMC3 with 128 KB PRG and 256 KB CHR.

Optional: Double Dragon II - Unified 1.1 - Expanded Audio (MMC5).bps
Use it INSTEAD of the main patch, on the same ROM (headered, 8CF69E4B). It contains every 1.1 change.
Result CRC32 E06FFB93   SHA-1 49D3E34877C7482167C9905D08A474001F06BEFD
The result is MMC5 with 256 KB PRG, 256 KB CHR and 8 KB PRG-RAM.

Both patches were tested on an Analogue Nt Mini.

VERSION HISTORY
1.1  Famicom art for the Mission 1 card and Mission 3 skyline; "CLUNK!"; cutscenes unfold line by line with
     reading-based page lengths and new button controls; ending speech spread across its two screens;
     mode menu heading, centering and two-player descriptions; continue screen fixes; optional Expanded
     Audio patch. Full list: CHANGELOG.md.
1.0  First release (2026-12-14).

CREDITS
Neon Parallax - concept, script, design, hardware testing
Made with the help of Claude (Anthropic) - ROM hacking, translation drafts, test tools
US cutscene artwork: Technos Japan / Acclaim
https://github.com/NeonParallax/double-dragon-ii-unified-edition

No ROMs are included.
