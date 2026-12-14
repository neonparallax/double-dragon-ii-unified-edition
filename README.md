# Double Dragon II: The Revenge – Unified Edition

**Version 1.0 · by Neon Parallax**

The best of both versions of Double Dragon II, in one game. Unified Edition pairs the Famicom original's gameplay with the US release's cutscene art, then goes further with a faithful new translation, fixed ending audio and a new final-boss defeat animation.

The base is the Japanese Famicom *Double Dragon II*, and its gameplay is untouched.

![screenshot 0](screenshots/shot_00_menu.png) ![screenshot 3](screenshots/shot_03.png) ![screenshot 11](screenshots/shot_11.png) ![final boss defeat](screenshots/boss_light.gif)

## What's changed

- **US cutscene art.** All 35 cutscene screens use the more detailed artwork of the US release.
- **A faithful new translation.** The English script was written fresh from the Japanese, in mixed-case lettering. Where the US version took liberties, the story beats are back:
  - the feud between the two fighting schools
  - who killed Marian
  - the final boss's reason for the fight, and his farewell
  - an ending that leaves the angel to the imagination
- **Fixed ending audio.** The music no longer stalls while cutscene pages load.
- **A new final-boss defeat animation.** The column of light around the fallen boss flares and flickers with the sound, then fades.

## What's unchanged

Difficulty, enemy balance and the title screen are the Japanese ones.

## Why start from the Japanese game

For players who know only the US release, the Famicom version plays differently in a few ways that matter. Its skill levels each cover the whole game: "Easy", "Normal" and "Difficult" all play all nine missions through to the full ending. In the US version, the lower skill levels end early, at Mission 3 and Mission 8, and only the top setting reaches Mission 9.

The settings also change the game itself. In Mission 6, for example, the disappearing platforms vary with the skill level, where the US version always shows one platform at a time. Nothing is sacrificed in challenge: "Difficult" has more aggressive enemies with more health than the US top setting. Continues are on by default, where the US version asks for a cheat code at the Game Over screen.

Unified Edition keeps that game and brings the US cutscene art and a faithful English story to it.

## Liberties taken

- **"MISSION 9: FATED SHOWDOWN"**: the Japanese title says only "Showdown". "Fated" is added emphasis.
- **"You'll be killed by your own selves"** (before Mission 8): a literal rendering, kept because it foreshadows the Mission 8 Illusion stage.

## Download

Get the zip from the [latest release](../../releases/latest), or the patch directly: [`Double Dragon II - Unified 1.0.bps`](patches/Double%20Dragon%20II%20-%20Unified%201.0.bps).

Apply it with any BPS patcher (Floating IPS, RomPatcher.js). BPS checks the ROM and refuses the wrong one. **No ROMs are provided.**

### Base ROM

`Double Dragon II - The Revenge (Japan).nes`, **with** a 16-byte iNES header.

| | CRC32 | SHA-1 |
|---|---|---|
| Base, with header (the patch applies to this) | `8CF69E4B` | `84e9953aefef23ec33766314af01c4b3c0e84b66` |
| Base, without header (No-Intro) | `A66596D9` | `3cc786f4b1b1e884354106793ce0a1159796c3d3` |
| Result | `F8565DF6` | `4dcc6ad83ae78ef85a80a903eddf7d2790c499a0` |

If your copy has no header (CRC32 `A66596D9`, the No-Intro file), add this header to the front first:

    4E 45 53 1A 08 10 40 00 00 00 00 00 00 00 00 00

## Technical notes

- The CHR ROM is expanded from 128 KB to 256 KB for the new art and lettering. It is still a standard MMC3 (TLROM-size) game, so it runs on emulators, flash carts and FPGA systems, and fits a real cartridge.
- Tested on an Analogue Nt Mini.

## Credits

- **Neon Parallax**: concept, script, design, hardware testing
- Made with the help of **Claude** (Anthropic): ROM hacking, translation drafts, test tools
- US cutscene artwork from the US release by Technos Japan / Acclaim

*Double Dragon II: The Revenge* is © Technos Japan / Arc System Works. This project distributes a patch only.
