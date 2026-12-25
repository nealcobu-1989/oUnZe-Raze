# Game files: what to copy and which versions work

[Español](GAME-FILES.es.md) · [Back to oUnZe Raze](../README.md)

The port includes no game data: you copy it from your own copy (Steam, GOG or the original discs). Unzip the port at the
root of the SD card first, then add the files below. Windows programs (`.exe`, `.dll`) are never used.

"Checked" means that the maintainer's own console was set up with exactly these files. "Should work" means that the engine
supports them, but nobody has tried them on this port: if you do, tell us how it went.

One folder per game inside `sdmc:/switch/raze/games/`, with any name. The launcher recognises each game by the size and
checksum of its files, as Raze does on PC, so the `.GRP` files may have any name.

| Game | Make this folder | Copy into it | Status |
| --- | --- | --- | --- |
| **Blood: Refreshed Supply** | `games/Blood/` | `BLOOD.RFF`, `GUI.RFF`, `sounds.rff`, `surface.dat`, `tables.dat`, `voxel.dat`, `blood.ini`, `tiles000.art` to `tiles018.art`, `blood02.ogg` to `blood09.ogg`, and the whole `addons` folder (Cryptic Passage, Death Wish, Marrow) | Checked (GOG) |
| Blood: Fresh Supply, One Unit Whole Blood | `games/Blood/` | The whole install folder | Should work |
| **Duke Nukem 3D** | `games/Duke3D/` | Atomic Edition 1.5: `DUKE3D.GRP` (44,356,548 bytes) and `DUKE.RTS`. Expansions beside it: Duke it out in D.C., Caribbean, Nuclear Winter | Checked (1.5) |
| Duke Nukem 3D: World Tour | `games/Duke3D/` | The whole install folder | Should work |
| **Shadow Warrior** | `games/ShadowWarrior/` | `SW.GRP`, `SW.RTS`, the music `track02.ogg` to `track14.ogg`; `WT.GRP` (Wanton Destruction) and `TwinDrag.grp` (Twin Dragon) | Checked (GOG Classic Complete) |
| **Exhumed / PowerSlave** | `games/Exhumed/` | `STUFF.DAT` and `BOOK.MOV`. On Steam or GOG they are in the DOS version's folder, for example `PWRSLAVE` | Checked (European Exhumed) |
| **Redneck Rampage** | `games/Redneck/` | `REDNECK.GRP` | Checked |
| **Redneck Rampage Rides Again** | `games/RedneckRides/` | Its own `REDNECK.GRP` and `REDNECK.RTS`. Keep it apart from the first game | Checked |
| **NAM** | `games/NAM/` | `NAM.GRP`, `NAM.RTS`, `GAME.CON` | Checked |
| **World War II GI** | `games/WW2GI/` | `WW2GI.GRP`, `WW2GI.RTS` | Checked |

- **Blood: Refreshed Supply** also ships folders that Raze does not use: `DOS`, `movie`, `vault`, `app`, `SC-55` and the
  `.kpf` files. Leave them out (the `DOS` folder alone is 3.4 GB).
- **"PowerSlave Exhumed"**, the 2022 remaster, is a different game made with another engine. Only the DOS version works.
- Maps, episodes and sprite packs go in `sdmc:/switch/raze/mods/`.
