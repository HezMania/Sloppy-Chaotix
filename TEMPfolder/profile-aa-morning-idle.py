import os,sys,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path.cwd();f=root/'TEMPfolder/aa-morning-fade';f.mkdir(exist_ok=True);rom=bytearray(Path('TEMPfolder/aa-release.32x').read_bytes())
calls=t.address('AA_PaletteCycle')+20;assert rom[calls:calls+2]==bytes.fromhex('6100')
asm=f""" org $7F000
 btst #2,($FFFFFFA6).w
 beq.s normal
 cmpi.b #1,($FFFFFFA7).w
 beq.s normal
 subq.b #1,($FFFFFFA7).w
 rts
normal:
 jsr (${t.address('AA_GetScenery'):X}).l
 jsr (${t.address('AA_InitScenery'):X}).l
 jmp (${calls+8:X}).l
"""
(f/'idle-early.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/idle-early.asm,{f}/idle-early.bin'],capture_output=True);assert not p.returncode,p.stdout
body=(f/'idle-early.bin').read_bytes();assert rom[0x7f000:0x7f000+len(body)]==bytes([255])*len(body);rom[0x7f000:0x7f000+len(body)]=body;struct.pack_into('>HIH',rom,calls,0x4ef9,0x7f000,0x4e71);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'idle-early.32x').write_bytes(rom);t.OUT=f;report={}
for variant,path in(('native-idle-early-lanes',str(f/'idle-early.32x')),):
 t.ROM=Path(path)
 for mode in(1,3):
  try:v=t.busy('auto',0,mode,True,30,0)
  except AssertionError as e:v=e.args[0]
  report[variant+str(mode)]=v;print(variant,mode,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
(f/'idle-early-lanes-report.json').write_text(json.dumps(report,indent=2)+'\n')
