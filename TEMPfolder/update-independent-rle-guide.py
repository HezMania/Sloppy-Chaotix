from pathlib import Path
p=Path('32x/README.md');s=p.read_bytes().decode('cp1252');a=s.index('To stay within the unchanged 258,048-byte renderer limit, only the final three');b=s.index('Shield overlap masks retain',a);s=s[:a]+'''To stay within the unchanged 258,048-byte renderer limit, the final four
explosion images (models 146-149) use the existing lossless resident RLE codec.
Their 6,082 raw bytes occupy a 1,684-byte aligned encoded range. All four
original images remain pixel-identical. `CommonRLEStart..CommonRLEEnd` bounds
their immutable encoded sources. `CommonRLEPixels` owns a separate 1,560-byte
resident decode buffer and one source key; generation rejects larger images.
The existing 2,304-byte `ShieldPixels` buffer keeps its own source key. Shield
animation and common effects never invalidate or overwrite each other's cache.
A new common decoded image still invalidates mirrored-image keys, because its
workspace address is reused for the next pose. Checkpoint artwork stays raw
and independent of both transient decoded-image workspaces.

'''+s[b:];s=s.replace('resident RLE frames 147-149.','resident RLE frames 146-149.');data=s.encode('cp1252');q=p.with_suffix('.md.tmp');q.write_bytes(data);q.replace(p)
