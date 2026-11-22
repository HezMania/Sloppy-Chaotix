from pathlib import Path
import struct,re
b=Path('TEMPfolder/cttz-invalid-renderer-auto.bin').read_bytes();ls=Path('TEMPfolder/cttz-release3-sh2.lst').read_text();names=['StageFrame','StageCommitted','CTTZResidentSource','ObjectArtBank','SSZCachedEnd','SSZCachedCount','SSZCacheTailOffset','SSZCacheCapacity','BGTexture','StageMaskBank','StageLevelBank','ObjectCommittedCount','ObjectFrameCount','ObjectFrameOrigin']
for name in names:
 a=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',ls,re.M)[1],16)&0x3ffff;print(name,hex(a),hex(struct.unpack_from('>I',b,a)[0]))
a=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',ls,re.M)[1],16)&0x3ffff;print('header',[hex(v)for v in struct.unpack_from('>16I',b,a)])
