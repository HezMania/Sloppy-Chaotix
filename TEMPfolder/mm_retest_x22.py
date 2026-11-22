import os,sys,re,struct,hashlib,json,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-ringcache22';t.LIST=base.with_suffix('.lst');rom=base.with_suffix('.32x').read_bytes()
for kind in ('base','xfirst'):
 s=(root/f'TEMPfolder/mm-hulls-reloc-{kind}9.asm').read_text()
 for name in ('Sonic_ResetOnFloor','MM_Init','AA_StandingSlot','MM_Sizes254','MM_HullActions'):
  s=re.sub(r'^'+name+r': equ \$[0-9A-F]+',name+': equ $'+format(t.address(name),'X'),s,flags=re.M)
 stem=root/f'TEMPfolder/mm-hulls-reloc-{kind}22';stem.with_suffix('.asm').write_text(s)
 p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
 blob=bytearray(rom);payload=stem.with_suffix('.bin').read_bytes();assert set(blob[0x7f000:0x7f000+len(payload)])=={255}
 blob[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',blob,t.address('MM_Obj254'),0x4ef9,0x7f000);struct.pack_into('>H',blob,0x18e,sum(struct.unpack('>'+str((len(blob)-512)//2)+'H',blob[512:]))&65535)
 fn=stem.with_suffix('.32x');fn.write_bytes(blob);t.ROM=fn
 out=root/f'TEMPfolder/mm-hulls-reloc-profile-{kind}22';out.mkdir(exist_ok=True);shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json');t.OUT=out
 try:print(kind,t.busy('auto',0,1,False,30,2),flush=True)
 except AssertionError as e:print(kind,'RESULT',e,flush=True)
os._exit(0)

