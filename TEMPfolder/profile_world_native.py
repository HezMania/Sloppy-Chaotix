import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();base=root/'TEMPfolder/world-release3.32x';os.environ['ENGINE_TEST_LISTING']=str(base.with_suffix('.lst'));os.environ['ENGINE_TEST_SH2_LISTING']=str(root/'TEMPfolder/world-release3-sh2.lst')
for name,labels in [('weather',['World_Cloud','World_Star']),('md',['World_DrawMD']),('palette',['World_ClawTop'])]:
 b=bytearray(base.read_bytes())
 for label in labels:struct.pack_into('>H',b,address(label),0x4e75)
 struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535)
 out=root/f'TEMPfolder/world-profile-{name}.32x';out.write_bytes(b);env=dict(os.environ,WORLD_TEST_ROM=str(out));p=subprocess.run([sys.executable,'tools/test_world_busy.py','auto','2','1','cabinet'],capture_output=True,text=True,env=env);print(name,p.returncode,p.stdout.split('REPORT ')[-1].split('\n')[0],flush=True)
