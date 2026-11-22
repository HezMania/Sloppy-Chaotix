import sys,os,struct,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();out={}
for name,labels in(('no-row-upload',('SSZ_UploadTerrainRow',)),('no-row',('BBZ_StreamTileRow',)),('no-column',('BBZ_StreamTileColumn',)),('no-row-column',('BBZ_StreamTileRow','BBZ_StreamTileColumn'))):
 rom=bytearray(base)
 for label in labels:struct.pack_into('>H',rom,t.address(label),0x4e75)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 p=t.ROOT/'TEMPfolder'/('aa4-'+name+'.32x');p.write_bytes(rom);t.ROM=p
 for act in(0,1):
  try:r=t.busy('auto',act,1,True)
  except AssertionError as e:r=e.args[0]
  out[name+str(act+1)]=r;print(name,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],r['first64_updates'],flush=True)
(t.ROOT/'TEMPfolder/aa4-native-stream-profile.json').write_text(json.dumps(out,indent=2));os._exit(0)
