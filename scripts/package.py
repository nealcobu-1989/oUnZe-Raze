#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Packs the release: package.py <built switch/<port> folder> <version> <output folder>
# Makes <output>/<name>-<version>.zip and SHA256SUMS.txt from the built program, the SD card guide, the game files guide
# and the licences. Game data in that folder is never packed. The version shown in the homebrew menu is written into the
# NRO's NACP; the program itself is not touched.
import hashlib, os, struct, sys, zipfile
PORT, NAME, PLACES = 'raze', 'ounze-raze', ('games', 'mods')
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SD, VER, OUT = sys.argv[1:4]
rd = lambda p: open(p, 'rb').read()
nro = rd(os.path.join(SD, PORT + '.nro'))
size, = struct.unpack_from('<I', nro, 0x18)
assert nro[0x10:0x14] == b'NRO0' and nro[size:size + 4] == b'ASET'
off, length = struct.unpack_from('<QQ', nro, size + 24)
assert length == 0x4000 and len(VER) < 16
at = size + off + 0x3060
base = 'switch/%s/' % PORT
files = {base + PORT + '.nro': nro[:at] + VER.encode().ljust(16, b'\0') + nro[at + 16:]}
for f in ('README-SD.txt', 'README.txt'):
    if os.path.exists(os.path.join(SD, f)): files[base + f] = rd(os.path.join(SD, f))
for f in ('GAME-FILES.md', 'GAME-FILES.es.md'): files[base + f] = rd(os.path.join(ROOT, 'docs', f))
for d in (os.path.join(ROOT, 'licenses'), os.path.join(SD, 'licenses')):
    for f in sorted(os.listdir(d)): files[base + 'licenses/' + f] = rd(os.path.join(d, f))
files[base + 'licenses/LICENSE.txt'] = rd(os.path.join(ROOT, 'LICENSE'))
launcher = os.path.join(ROOT, 'launcher')
if os.path.isdir(launcher):
    for f in os.listdir(launcher):
        if f.startswith('OFL-'): files[base + 'licenses/' + f] = rd(os.path.join(launcher, f))
for place in PLACES: files[base + place + '/PUT-GAME-FILES-HERE.txt'] = b'Your game files go here. See GAME-FILES.md.\r\n'
os.makedirs(OUT, exist_ok=True)
out = '%s-%s.zip' % (NAME, VER)
with zipfile.ZipFile(os.path.join(OUT, out), 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in sorted(files):
        i = zipfile.ZipInfo(n, (2026, 12, 25, 12, 0, 0)); i.external_attr = 0o644 << 16; i.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(i, files[n])
open(os.path.join(OUT, 'SHA256SUMS.txt'), 'w', newline='\n').write('%s  %s\n' % (hashlib.sha256(rd(os.path.join(OUT, out))).hexdigest(), out))
print(out, len(files), 'files')
