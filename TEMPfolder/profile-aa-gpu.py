import sys,re,struct,os,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();results={}
for name in('baseline','DrawRopeLine','DrawAAMeshRecord','ObjectWorker'):
 rom=bytearray(base)
 if name!='baseline':
  a=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)-0x6000000+0xa0000
  rom[a:a+4]=bytes.fromhex('000b0009')
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 p=t.ROOT/'TEMPfolder'/('aa-diag-'+name+'.32x');p.write_bytes(rom);t.ROM=p
 try:r=t.busy('auto',4,1,True)
 except AssertionError as e:r=e.args[0]
 results[name]=r;print(name,r,flush=True)
(t.ROOT/'TEMPfolder/aa-gpu-profile.json').write_text(json.dumps(results,indent=2));os._exit(0)


