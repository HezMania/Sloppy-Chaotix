from pathlib import Path
import struct
r=Path.cwd();a=(r/'TEMPfolder/mm-release76.32x').read_bytes();b=(r/'TEMPfolder/cttz-release1.32x').read_bytes()
for name,native,shader in [('cttz1-old76shader',b,a),('mm76-cttz1shader',a,b)]:
 out=bytearray(native);n=struct.unpack_from('>I',shader,0x3dc)[0];out[0xa0000:0xa0000+n]=shader[0xa0000:0xa0000+n];struct.pack_into('>I',out,0x3dc,n);struct.pack_into('>H',out,0x18e,sum(struct.unpack('>'+str((len(out)-512)//2)+'H',out[512:]))&65535);(r/'TEMPfolder'/(name+'.32x')).write_bytes(out)
