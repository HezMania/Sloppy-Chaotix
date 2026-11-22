import sys,os,struct,subprocess,shutil,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-ringcache22.lst';raw=(root/'TEMPfolder/mm-ringcache22.32x').read_bytes()
for variant in('base','onceclear'):
 stem=root/f'TEMPfolder/mm-hull-clear-{variant}22';s=(root/'TEMPfolder/mm-hulls-reloc-base22.asm').read_text()
 if variant=='onceclear':
  s=s.replace('MM_HullContacts:\n clr.b $3F(a0)\n','MM_HullContacts:\n');s=s.replace('@captured:\n','@captured:\n clr.b $3F(a0)\n')
 stem.with_suffix('.asm').write_text(s);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_Obj254'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x')
 out=root/f'TEMPfolder/mm-hull-clear-{variant}22';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 try:print(variant,t.busy('auto',0,1,False,30,2),flush=True)
 except AssertionError as e:print(variant,'RESULT',e,flush=True)
os._exit(0)
