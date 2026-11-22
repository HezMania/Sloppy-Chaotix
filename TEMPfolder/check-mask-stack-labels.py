import re
from pathlib import Path
def labels(p):return {m[2]:int(m[1],16)for m in re.finditer(r'^([0-9A-F]+)[^\n]*?\b([A-Za-z_][A-Za-z_0-9]*):',Path(p).read_text(),re.M)}
a=labels('32x/generated/sh2.lst');b=labels('TEMPfolder/mask-stack-sh2.lst')
changes=[(n,hex(v),hex(b[n]))for n,v in a.items()if n in b and v!=b[n]]
assert changes==[('ObjectPixelSkip',hex(a['ObjectPixelSkip']),hex(a['ObjectPixelSkip']-2))],changes
assert set(a)==set(b),(set(a)-set(b),set(b)-set(a))
print('PASS all external/shared/private ABI labels unchanged; internal skip moves2B',changes)
