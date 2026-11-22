import sys,os,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();origcore=t.core;out={}
for label in('Mars_SendHud','Mars_SendObjects','Mars_SendStage'):
 rom=bytearray(base);a=t.address(label);n=10 if label=='Mars_SendObjects' else 6
 asm=' org $7FF00\n tst.b ($FFFFF5DF).w\n beq.s original\n moveq #0,d0\n rts\noriginal:\n'
 asm+=' dc.b '+','.join('$'+format(b,'02X') for b in base[a:a+n])+'\n jmp ($'+format(a+n,'X')+').l\n'
 Path('TEMPfolder/pub-profile.asm').write_text(asm);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/pub-profile.asm,TEMPfolder/pub-profile.bin'],capture_output=True);assert not r.returncode,r.stdout
 code=Path('TEMPfolder/pub-profile.bin').read_bytes();assert rom[0x7ff00:0x80000]==bytes([255])*256
 rom[0x7ff00:0x7ff00+len(code)]=code;struct.pack_into('>HI',rom,a,0x4ef9,0x7ff00)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 p=Path('TEMPfolder/aa12-no-'+label+'.32x');p.write_bytes(rom);t.ROM=p
 def core(*args,**kwargs):
  c=origcore(*args,**kwargs);c.byte(0xf5df,1);return c
 t.core=core
 for act in(0,1):
  try:r=t.busy('auto',act,1,True)
  except AssertionError as e:r=e.args[0]
  out[label+str(act+1)]=r;print(label,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
Path('TEMPfolder/aa12-publish-profile.json').write_text(json.dumps(out,indent=2));os._exit(0)
