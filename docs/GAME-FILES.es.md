# Archivos del juego: qué copiar y qué versiones sirven

[English](GAME-FILES.md) · [Volver a oUnZe Raze](../README.es.md)

El port no incluye datos del juego: los copias de tu propia copia (Steam, GOG o los discos originales). Primero descomprime el
port en la raíz de la SD y después agrega los archivos de abajo. Los programas de Windows (`.exe`, `.dll`) nunca se usan.

"Verificado" quiere decir que la consola del mantenedor se armó con esos mismos archivos. "Debería servir" quiere decir que
el motor los soporta, pero nadie los ha probado en este port: si lo haces, cuéntanos cómo te fue.

Una carpeta por juego dentro de `sdmc:/switch/raze/games/`, con el nombre que quieras. El launcher reconoce cada juego por
el tamaño y el checksum de sus archivos, como hace Raze en PC, así que los `.GRP` pueden llamarse de cualquier forma.

| Juego | Crea esta carpeta | Copia adentro | Estado |
| --- | --- | --- | --- |
| **Blood: Refreshed Supply** | `games/Blood/` | `BLOOD.RFF`, `GUI.RFF`, `sounds.rff`, `surface.dat`, `tables.dat`, `voxel.dat`, `blood.ini`, de `tiles000.art` a `tiles018.art`, de `blood02.ogg` a `blood09.ogg`, y la carpeta `addons` completa (Cryptic Passage, Death Wish, Marrow) | Verificado (GOG) |
| Blood: Fresh Supply, One Unit Whole Blood | `games/Blood/` | Toda la carpeta de instalación | Debería servir |
| **Duke Nukem 3D** | `games/Duke3D/` | Atomic Edition 1.5: `DUKE3D.GRP` (44.356.548 bytes) y `DUKE.RTS`. Las expansiones van al lado: Duke it out in D.C., Caribbean, Nuclear Winter | Verificado (1.5) |
| Duke Nukem 3D: World Tour | `games/Duke3D/` | Toda la carpeta de instalación | Debería servir |
| **Shadow Warrior** | `games/ShadowWarrior/` | `SW.GRP`, `SW.RTS`, la música de `track02.ogg` a `track14.ogg`; `WT.GRP` (Wanton Destruction) y `TwinDrag.grp` (Twin Dragon) | Verificado (GOG Classic Complete) |
| **Exhumed / PowerSlave** | `games/Exhumed/` | `STUFF.DAT` y `BOOK.MOV`. En Steam o GOG están en la carpeta de la versión DOS, por ejemplo `PWRSLAVE` | Verificado (Exhumed europeo) |
| **Redneck Rampage** | `games/Redneck/` | `REDNECK.GRP` | Verificado |
| **Redneck Rampage Rides Again** | `games/RedneckRides/` | Sus propios `REDNECK.GRP` y `REDNECK.RTS`. Mantenlo aparte del primero | Verificado |
| **NAM** | `games/NAM/` | `NAM.GRP`, `NAM.RTS`, `GAME.CON` | Verificado |
| **World War II GI** | `games/WW2GI/` | `WW2GI.GRP`, `WW2GI.RTS` | Verificado |

- **Blood: Refreshed Supply** trae carpetas que Raze no usa: `DOS`, `movie`, `vault`, `app`, `SC-55` y los `.kpf`. No las
  copies (solo `DOS` pesa 3,4 GB).
- **"PowerSlave Exhumed"**, la remasterización de 2022, es otro juego, hecho con otro motor. Solo sirve la versión DOS.
- Los mapas, episodios y paquetes de sprites van en `sdmc:/switch/raze/mods/`.
