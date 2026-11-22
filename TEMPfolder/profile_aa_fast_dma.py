import sys,json,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();rom=bytearray((r/'TEMPfolder/aa-engine3.32x').read_bytes());a,b=address('SSZ_UploadTerrainRow'),address('SSZ_RemapPLC');body=bytes(rom[a:b]);save=bytes.fromhex('48e780c0');assert body.count(save)==1;p=a+body.index(save);rom[p:p+4]=bytes.fromhex('4e714e71')
call=struct.pack('>HI',0x4eb9,address('BBZ_UploadArt'));assert body.count(call)==1;p=a+body.index(call);rom[p:p+2]=bytes.fromhex('4ef9')
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
folder=r/'TEMPfolder/aa-fast-dma';folder.mkdir(exist_ok=True);(folder/'patched.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=folder;report={}
for act in (0,4):
 for mode in (1,3):
  try:v=t.busy('auto',act,mode,True)
  except AssertionError as e:v=e.args[0]
  report[f'{act+1}-{mode}']=v;print(act+1,mode,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
(folder/'report.json').write_text(json.dumps(report,indent=2)+'\n')
