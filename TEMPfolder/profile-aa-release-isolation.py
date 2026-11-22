import os,sys,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path.cwd();f=root/'TEMPfolder/aa-morning-fade';f.mkdir(exist_ok=True);rom=bytearray(Path('TEMPfolder/aa-release.32x').read_bytes())
asm=""" org $7F000
 addq.w #1,($FFFFFFBE).w
 moveq #1,d7
 cmpi.w #8,($FFFFFFBE).w
 blo.s done
 moveq #0,d7
done:
 rts
"""
(f/'nop.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/nop.asm,{f}/nop.bin'],capture_output=True);assert not p.returncode,p.stdout
body=(f/'nop.bin').read_bytes();assert rom[0x7f000:0x7f000+len(body)]==bytes([255])*len(body);rom[0x7f000:0x7f000+len(body)]=body;struct.pack_into('>HI',rom,t.address('AA_FadePalette'),0x4ef9,0x7f000);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'nop.32x').write_bytes(rom);t.OUT=f;report={}
for variant,path in(('baseline','TEMPfolder/aa-release.32x'),('no-fade-work',str(f/'nop.32x'))):
 t.ROM=Path(path)
 for mode in(1,3):
  try:v=t.busy('auto',0,mode,True,30,0)
  except AssertionError as e:v=e.args[0]
  report[variant+str(mode)]=v;print(variant,mode,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
(f/'release-isolation-report.json').write_text(json.dumps(report,indent=2)+'\n')
