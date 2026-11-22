import os,sys,struct,subprocess
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/mm-unroll31.lst');sys.path.insert(0,'tools');from test_32x_sonic import address as a
b=bytearray((r/'TEMPfolder/mm-unroll31.32x').read_bytes());changes=[]
for name in ('MM_FastFindFloor','MM_FastFindFloor2','MM_FastFindWall','MM_FastFindWall2','MM_BGFindNearestTile'):
 start=a(name)
 for old,new in [('30388006ef48','3038f77e4e71'),('30388002ef48','3038f77c4e71')]:
  p=b.find(bytes.fromhex(old),start,start+40);assert p>=0,(name,old);b[p:p+6]=bytes.fromhex(new);changes.append((name,hex(p)))
p=a('MM_RingHeight')+6;assert b[p:p+6]==bytes.fromhex('302bfffcef48');b[p:p+6]=bytes.fromhex('3038f77e4e71')
start=a('MM_InitPlacementCount');prefix=b[start:start+6]
asm=f''' org $7F400
 dc.b {','.join('$%02X'%x for x in prefix)}
 move.w ($FFFF8002).w,d0
 lsl.w #7,d0
 move.w d0,($FFFFF77C).w
 move.w ($FFFF8006).w,d0
 lsl.w #7,d0
 move.w d0,($FFFFF77E).w
 jmp (${start+6:X}).l
''';p=r/'TEMPfolder/mm-bounds-cache.asm';p.write_text(asm);q=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(p)+','+str(p.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout
blob=p.with_suffix('.bin').read_bytes();assert b[0x7f400:0x7f400+len(blob)]==b'\xff'*len(blob);b[0x7f400:0x7f400+len(blob)]=blob;struct.pack_into('>HI',b,start,0x4ef9,0x7f400);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);(r/'TEMPfolder/mm-bounds-cache.32x').write_bytes(b);print(changes)
