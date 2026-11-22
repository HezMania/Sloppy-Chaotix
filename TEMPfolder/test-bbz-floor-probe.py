import os,sys,json
from pathlib import Path
r=Path.cwd();os.environ['ENGINE_TEST_ROM']=str(r/'TEMPfolder/bbz-bridge-fixture.32x');os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/bbz-bridge-combined.lst');sys.path.insert(0,'tools')
from test_spring2 import Native,P,Q,address
n=Native('auto');c=n.c
for name,base in[('map128/BBZ5.bin',0),('levels/bbz5.bin',0x8000)]:
 for i,v in enumerate((r/name).read_bytes()):c.byte(base+i,v)
c.word(0xfe10,0x204);c.byte(0xff8d,0);n.long(0xf796,address('Col_BBZ5'));n.long(0xf5a0,address('Col_BBZ5_Secondary'))
rows=[]
for y in range(0x4b0,0x4e1,4):
 x=0xe90
 n.actor(P,x,y);c.byte(P+4,4)
 regs=n.call('ObjFloorDist',a0=P)
 d=regs[1]&65535;d=d-65536 if d&32768 else d
 rows.append([y,d,y+19+d])
print(rows,flush=True)
(r/'32x/generated/bbz-boss-floor-probe.json').write_text(json.dumps(dict(cases=rows,scope='Normal BBZ5 imported collision floor sensors; native call fixture, no gameplay/render timing claim'),indent=2)+'\n');sys.stdout.flush();os._exit(0)
