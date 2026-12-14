# Double Dragon II: The Revenge – Unified Edition

**Japanese Famicom version in English, with US art, fixed ending audio, and a new final-boss animation.**

An English translation of the Famicom version of Double Dragon II: The Revenge.

![screenshot 0](screenshots/shot_00_menu.png) ![screenshot 3](screenshots/shot_03.png) ![screenshot 11](screenshots/shot_11.png) ![final boss defeat](screenshots/boss_light.gif)

## Features

- **US cutscene art.** All 35 cutscene screens use the more detailed artwork of the US release.
- **Revised story.** A new English script, restored from the Japanese with care. Where the US version took liberties, the story beats are back: the feud between the two fighting schools, who killed Marian, the final boss's reason for the fight and his farewell, and an ending that leaves the angel to the imagination. Mixed-case lettering.
- **Fixed ending audio.** The music no longer stalls while cutscene pages load.
- **New final-boss defeat.** The column of light around the fallen boss flares and flickers with the sound, then fades.

The game itself is the Japanese one: its difficulty, enemy balance and title screen are unchanged. Easy, Normal and Difficult each let you play all nine missions to the full ending, unlike the US version's skill levels, which can end the game early.

## Liberties taken

- **"MISSION 9: FATED SHOWDOWN".** The Japanese title says only "Showdown". "Fated" is added emphasis.
- **"You'll be killed by your own selves."** A literal rendering, kept because it foreshadows the Mission 8 Illusion stage.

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
