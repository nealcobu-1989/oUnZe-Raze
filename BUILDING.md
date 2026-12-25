# Building oUnZe Raze

1. Install devkitPro with the Switch development tools: <https://devkitpro.org/wiki/Getting_Started>.
2. Install libounce and OunceVK from ouncebrew: add their `[ounce]` repository (<https://github.com/ouncebrew/pacman>) or
   download the packages from their GitHub releases.
3. In devkitPro's MSYS2 shell, at the root of this repository:

   ```sh
   ./scripts/setup-devkitpro.sh                                                # with the [ounce] repository
   ./scripts/setup-devkitpro.sh libounce-*.pkg.tar.zst ouncevk-*.pkg.tar.zst   # or with downloaded packages
   scripts/build.sh
   ```

The result is in `work/sd/switch/raze/`, ready to copy to the SD card. The script downloads every source at a fixed commit, applies the
patches and packages the `.nro`. Sources and build trees stay in `work/`.

The releases were built on Windows with libounce 20261127-1 and OunceVK 20261123.1-1. Linux and macOS have not been tried.
The source also builds for the original Switch, but that build has not been tested on a console.
