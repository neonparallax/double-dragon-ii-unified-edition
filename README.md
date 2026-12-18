# Double Dragon II: The Revenge – Unified Edition

**Version 1.1 · by Neon Parallax**

Both versions of Double Dragon II, in one game. Unified Edition pairs the Famicom original's gameplay with the US release's cutscene art, then goes further with a faithful new translation, cutscenes that unfold line by line, menu fixes, fixed ending audio and a new final-boss defeat animation. An optional Expanded Audio patch adds bass lines and keeps sound effects from cutting the music, for systems that play MMC5 audio.

The base is the Japanese Famicom *Double Dragon II*, and its gameplay is untouched.

![Mission 3 page building up to "CLUNK!"](screenshots/m3_clunk.gif)
![Mission 1 eye banner fading to the face](screenshots/m1_eye_banner.gif)
![Mode menu with the two-player descriptions](screenshots/mode_menu_2p.gif)

## What's changed

- **Cutscene art from both versions.** Most screens use the more detailed artwork of the US release. Two use the Famicom art: the Mission 1 card's eye banner, whose orange sides fade away to leave the face, and the Mission 3 skyline, which gains the spire from the US picture and a few twinkling windows.
- **A faithful new translation.** The English script was written fresh from the Japanese, in mixed-case lettering. Where the US version took liberties, the story beats are back:
  - the feud between the two fighting schools
  - who killed Marian
  - the final boss's reason for the fight, and his farewell
  - an ending that leaves the angel to the imagination
- **Cutscenes that unfold.** Lines appear one after another as each scene plays out, and the mission title comes last. Each page lasts about as long as its text takes to read, and pages that end on a mission title wait for a button press. A or B moves on one step; Start skips the rest of a mission's cutscene. The ending plays at its original pace, timed to its music.
- **"CLUNK!"** Mission 3's sound word, as Billy and Jimmy grab the escaping helicopter. The Japanese game has a hard-grab sound there, the US version spelled out "G·R·A·S·P", and 1.0 used "CLANK!". "CLANK!" suggests metal on metal, which is not what a grab is, so 1.1 uses "CLUNK!": a lower, duller word, redrawn in new lettering and paired with one of the game's own low impact sounds.
- **Menus.** The mode menu carries the US heading "DOUBLE DRAGON II: THE REVENGE", sits centered, and describes the two-player modes: in Play A the players can't hit each other, in Play B they can. The continue screen after a Game Over offers "CONTINUE" and "NEW GAME", with a heart cursor. 1.0 showed "START" there, with a "?" where the heart belongs; "START" next to "CONTINUE" did not say what it would start, and "NEW GAME" says it starts the game over.
- **Fixed ending audio.** The music no longer stalls while cutscene pages load.
- **A new final-boss defeat animation.** The column of light around the fallen boss flares and flickers with the sound, then fades.

## What's unchanged

Gameplay, difficulty, enemy balance and the title screen are the Japanese ones.

## Why start from the Japanese game

For players who know only the US release, the Famicom version plays differently in a few ways that matter. Its skill levels each cover the whole game: "Easy", "Normal" and "Difficult" all play all nine missions through to the full ending. In the US version, the lower skill levels end early, at Mission 3 and Mission 8, and only the top setting reaches Mission 9.

The settings also change the game itself. In Mission 6, for example, the disappearing platforms vary with the skill level, where the US version always shows one platform at a time. Nothing is sacrificed in challenge: "Difficult" has more aggressive enemies with more health than the US top setting. Continues are on by default, where the US version asks for a cheat code at the Game Over screen.

Unified Edition keeps that game and brings the US cutscene art and a faithful English story to it.

## Expanded Audio (optional, MMC5)

A second, optional patch is a complete version of Unified 1.1, used instead of the main patch on the same ROM. It moves the game to the MMC5 mapper and uses its two extra sound channels:

- **Sound effects no longer cut the music.** Sound effects that took over the music's pulse channels now play on the MMC5 channels, so the music keeps playing under them. Effects on the noise channel still drop the drums briefly, as in the original, and the short jingles still take over the music on purpose.
- **Bass lines.** The game's own bass is doubled on an extra channel, mostly an octave lower, for more weight. The tunes are not changed.

Expanded Audio needs a system or emulator that plays MMC5 expansion audio. Where that audio isn't heard (an unmodified NES, or a cart that runs MMC5 without its sound, such as the PowerPak), the moved effects and the bass go silent, and the game sounds worse than with the main patch. **If in doubt, use the main patch.**

## Liberties taken

- **"MISSION 9: FATED SHOWDOWN"**: the Japanese title says only "Showdown". "Fated" is added emphasis.
- **"You'll be killed by your own selves"** (before Mission 8): a literal rendering, kept because it foreshadows the Mission 8 Illusion stage.

## Download

Get the zip from the [latest release](../../releases/latest), or the patches directly:
- Main patch: [`Double Dragon II - Unified 1.1.bps`](patches/Double%20Dragon%20II%20-%20Unified%201.1.bps)
- Optional: [`Double Dragon II - Unified 1.1 - Expanded Audio (MMC5).bps`](patches/Double%20Dragon%20II%20-%20Unified%201.1%20-%20Expanded%20Audio%20(MMC5).bps)

Pick one: each patch is a complete version on its own. Apply it with any BPS patcher (Floating IPS, RomPatcher.js). BPS checks the ROM and refuses the wrong one. **No ROMs are provided.**

### Base ROM

`Double Dragon II - The Revenge (Japan).nes`, **with** a 16-byte iNES header.

| | CRC32 | SHA-1 |
|---|---|---|
| Base, with header (both patches apply to this) | `8CF69E4B` | `84e9953aefef23ec33766314af01c4b3c0e84b66` |
| Base, without header (No-Intro) | `A66596D9` | `3cc786f4b1b1e884354106793ce0a1159796c3d3` |
| Result, main patch (MMC3) | `392E5B95` | `9756794A432C25453255A2DF47F9294CE876ADAC` |
| Result, Expanded Audio (MMC5) | `E06FFB93` | `49D3E34877C7482167C9905D08A474001F06BEFD` |

If your copy has no header (CRC32 `A66596D9`, the No-Intro file), add this header to the front first:

    4E 45 53 1A 08 10 40 00 00 00 00 00 00 00 00 00

## Technical notes

- Main patch: the CHR ROM is expanded from 128 KB to 256 KB for the new art and lettering. It is still a standard MMC3 (TLROM-size) game, so it runs on emulators, flash carts and FPGA systems, and fits a real cartridge.
- Expanded Audio: MMC5 with 256 KB PRG, 256 KB CHR and 8 KB PRG-RAM. Its extra sound only plays where MMC5 expansion audio is supported.
- Both tested on an Analogue Nt Mini.

## Version history

See [CHANGELOG.md](CHANGELOG.md).

## Credits

- **Neon Parallax**: concept, script, design, hardware testing
- Made with the help of **Claude** (Anthropic): ROM hacking, translation drafts, test tools
- US cutscene artwork from the US release by Technos Japan / Acclaim

*Double Dragon II: The Revenge* is © Technos Japan / Arc System Works. This project distributes a patch only.
