<img src="docs/icon.jpg" alt="Ícono de oUnZe Raze" width="128" align="right">

# oUnZe Raze

**Blood, Duke Nukem 3D, Shadow Warrior, Redneck Rampage, Exhumed / PowerSlave, NAM y World War II GI en la Nintendo Switch 2**, con [Raze](https://github.com/ZDoom/Raze) y Vulkan.

[English](README.md) · [Descargas](https://github.com/nealcobu-1989/oUnZe-Raze/releases) · [Archivos del juego](docs/GAME-FILES.es.md) · [Los otros ports](#los-otros-ports)

> No oficial y sin datos del juego: necesitas tu propia copia. Los problemas de este port se reportan aquí.

## Instalación

1. Descomprime el release en la raíz de la SD.
2. Crea una carpeta por juego en `sdmc:/switch/raze/games/` y copia cada juego en la suya.
3. Ábrelo desde el menú homebrew.

[Archivos del juego](docs/GAME-FILES.es.md) dice qué copiar, con tamaños, y qué ediciones sirven.

## Qué hace

- Encuentra solo los juegos y sus expansiones: Cryptic Passage, Death Wish y Marrow en Blood; Duke it out in D.C., Caribbean y
  Nuclear Winter en Duke; Wanton Destruction y Twin Dragon en Shadow Warrior.
- Recuerda lo que jugaste, con partidas separadas y favoritos, y carga complementos desde `mods/`.
- Cinemáticas, vibración, giroscopio, fps y resolución a elección, y launcher en once idiomas.

## Cómo se construyó

Raze comparte sus bases con UZDoom, así que el port partió de la capa de plataforma de oUnZeDoom. Vulkan va enlazado dentro del
programa y dibuja directo en la ventana de la consola. El launcher reconoce los juegos con la misma tabla que usa Raze en PC, y
los videos `.ogv` de los episodios nuevos de Blood corren con FFmpeg.

El detalle técnico está en [el README en inglés](README.md#how-it-was-built).

## Agradecimientos

A **Christoph Oelckers** y los colaboradores de Raze, y a los proyectos sobre los que está hecho: **EDuke32**, **NBlood**,
**PCExhumed** y **BuildGDX**. A **Ken Silverman** por Build. A **DidierSardine** y **Renan (Æon)** por lo que enseñaron sus ports.

Parte del código tiene la licencia BUILD de Ken Silverman: se puede compartir gratis, pero **no vender**.

## Hecho con Claude

Este port se desarrolló con **Claude**, el modelo de IA de Anthropic. Claude escribió la mayor parte del código, los parches,
los scripts y la documentación. El mantenedor del proyecto dirigió el trabajo, decidió qué debía ser el port y lo probó en una
Switch 2 real.

## Los otros ports

- [oUnZeDoom](https://github.com/nealcobu-1989/oUnZeDoom): Doom, Heretic, Hexen, Strife y mods
- [oUnZe-Quake](https://github.com/nealcobu-1989/oUnZe-Quake): Quake
- [oUnZe-Quake2](https://github.com/nealcobu-1989/oUnZe-Quake2): Quake II
- [oUnZe-Hexen2](https://github.com/nealcobu-1989/oUnZe-Hexen2): Hexen II
- [oUnZe-RTCW](https://github.com/nealcobu-1989/oUnZe-RTCW): Return to Castle Wolfenstein
- [libounze](https://github.com/nealcobu-1989/libounze): la librería que comparten, para quien quiera traer otro motor
