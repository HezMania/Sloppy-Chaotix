import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();base=root/'TEMPfolder/world-release3.32x';os.environ['ENGINE_TEST_LISTING']=str(base.with_suffix('.lst'));os.environ['ENGINE_TEST_SH2_LISTING']=str(root/'TEMPfolder/world-release3-sh2.lst');b=bytearray(base.read_bytes());free=0x7fe00;assert b[free:free+256]==b'\xff'*256
start,end=address('World_DrawMD'),address('World_Display');original=b[start:end];prefix=struct.pack('>3H',0x4a68,0x44,0x6606)+struct.pack('>HI',0x4ef9,address('DisplaySprite'));b[free:free+len(prefix)+len(original)]=prefix+original;struct.pack_into('>HI',b,start,0x4ef9,free)
struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);p=root/'TEMPfolder/world-fast-md.32x';p.write_bytes(b);result=subprocess.run([sys.executable,'tools/test_world_busy.py','auto','2','1','cabinet'],capture_output=True,text=True,env=dict(os.environ,WORLD_TEST_ROM=str(p)));print(result.stdout,result.stderr)
