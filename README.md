# Double Dragon II: The Revenge – Unified Edition

**Version 1.1 · by Neon Parallax**

Both versions of Double Dragon II, in one game. The Famicom original and the US release each have something the other lacks. The Famicom game is the more complete game to play, and its story is told in full. The US release redrew most of the cutscene art in more detail, but its script rewrote much of the story. **Unified Edition** takes the Famicom game, gives it the US cutscene art and a faithful new English translation, and then refines how the cutscenes play, fixes the menus and the ending audio, and adds a new final-boss defeat animation. An optional Expanded Audio patch adds bass lines and keeps sound effects from cutting the music, for systems that play MMC5 audio.

The base is the Japanese Famicom *Double Dragon II*, and its gameplay is untouched.

![Mission 3 page building up to "CLUNK!"](screenshots/m3_clunk.gif)
![Mission 1 eye banner fading to the face](screenshots/m1_eye_banner.gif)
![Mode menu with the two-player descriptions](screenshots/mode_menu_2p.gif)

## What's changed

### Cutscene art from both versions

The US release redrew the cutscenes with more detailed artwork. Unified uses the US art on most screens and keeps the two Famicom drawings that work better:

- **Mission 1 card.** The Famicom game opens Mission 1 with a pair of eyes on a wide orange banner. The US version cropped it down to the eyes and added a new page with a fighter. Unified shows the Famicom banner, fades its orange sides away to leave the face, then moves on to the US fighter page.
- **Mission 3 skyline.** Unified uses the Famicom city, with its colored lights, and adds the spire from the US picture. A few of its windows twinkle.

### Story and text

- **A faithful new translation.** The English script was written fresh from the Japanese, in mixed-case lettering, where the US version used capitals only. Where the US version took liberties, the story beats are back:
  - the feud between the two fighting schools
  - who killed Marian
  - the final boss's reason for the fight, and his farewell
  - an ending that leaves the angel to the imagination
- **"CLUNK!"** When Billy and Jimmy grab the escaping helicopter in Mission 3, the Japanese game shows a hard-grab sound word. The US version spelled out "G·R·A·S·P", and Unified 1.0 used "CLANK!", which suggests metal on metal. 1.1 uses "CLUNK!", a lower, duller word, in new lettering, and pairs it with one of the game's own low impact sounds.
- **Ending speech rebalanced.** In 1.0, the first page of the final boss's speech held 47 words for its ten seconds, more than most players can read. 1.1 moves its second half to the next page, which had room. The words are the same.

### Cutscene pacing and controls

- **Pages that unfold.** In the original game, each cutscene page appears all at once, and every mission page stays up for the same ten seconds, however much or little it says. Unified builds each page in beats: lines appear one after another as the scene plays out, and the mission title comes last. A page lasts about as long as its text takes to read. Pages that end on a mission title wait for a button press, so the mission starts when the player is ready.
- **Buttons.** Originally, A or Start only turned the page, and a mission's cutscene couldn't be skipped as a whole. Now A or B moves on one step, and Start skips the rest of a mission's cutscene, as it already did for the opening.
- **The ending keeps its timing.** Its pages are timed to the music, so it plays at its original pace and still can't be skipped.

### Menus

- **Mode menu.** Unified keeps the Famicom mode menu and gives it the heading from the US release, "DOUBLE DRAGON II: THE REVENGE". The menu is now centered on the screen; in the original it sits slightly off to one side. The menu never said how the two two-player modes differ, so a line under the options now does: Play A "CAN'T HIT EACH OTHER", Play B "CAN HIT EACH OTHER".
- **Continue screen.** The Famicom game offers a continue screen after a Game Over, with "CONTINUE" and "START". In 1.0 its heart cursor showed up as a "?". That is fixed, and "START" now reads "NEW GAME". Next to "CONTINUE", "START" can be taken for "carry on", but it starts the game over from Mission 1, so a player could lose their progress by accident.

### Sound and the final boss

- **Fixed ending audio.** In the original, the ending music stalls each time a cutscene page loads. In Unified it plays through.
- **A new final-boss defeat animation.** The original shows the fallen boss in a column of light as a still picture. Unified animates the light with the sound: it flares and flickers, then fades.

## What's unchanged

Gameplay, difficulty, enemy balance and the title screen are the Japanese ones.

## Why start from the Japanese game

For players who know only the US release, the Famicom version plays differently in a few ways that matter. Its skill levels each cover the whole game: "Easy", "Normal" and "Difficult" all play all nine missions through to the full ending. In the US version, the lower skill levels end early, at Mission 3 and Mission 8, and only the top setting reaches Mission 9.

The settings also change the game itself. In Mission 6, for example, the disappearing platforms vary with the skill level, where the US version always shows one platform at a time. Nothing is sacrificed in challenge: "Difficult" has more aggressive enemies with more health than the US top setting. Continues are on by default, where the US version asks for a cheat code at the Game Over screen.

Unified Edition keeps that game and brings the US cutscene art and a faithful English story to it.

## Expanded Audio (optional, MMC5)

The NES has four main sound channels: two pulse channels, a triangle and a noise channel. In the original game, sound effects borrow one of these channels while they play, so part of the music drops out each time. The MMC5 chip, found in a few NES cartridges, adds two more pulse channels.

Expanded Audio is a second, complete version of Unified 1.1 that moves the game to the MMC5 and puts those channels to use. Use it instead of the main patch, on the same ROM.

- **Sound effects no longer cut the music.** Effects that took over the music's pulse channels now play on the MMC5 channels, so the melody and harmony carry on under them. Effects on the noise channel still drop the drums briefly, as in the original, and the short jingles still take over the music on purpose.
- **Bass lines.** In the original, the bass is carried by the triangle channel alone. Expanded Audio adds a bass part on an MMC5 channel, arranged song by song: some songs double the game's own bass an octave lower, and many have a part written to complement the music. The guiding principle was that the bass should feel as if it had always been there, not to remix the music. The melodies are unchanged.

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
