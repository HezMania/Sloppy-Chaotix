import os,sys,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path.cwd();f=root/'TEMPfolder/aa-morning-fade';f.mkdir(exist_ok=True);rom=bytearray(Path('TEMPfolder/aa-final.32x').read_bytes())
asm=""" org $7F000
 lea ($FFFFFB00).w,a1
 moveq #63,d6
 moveq #0,d7
color:
 move.w (a0)+,d0
 move.w (a1),d1
 cmp.w d0,d1
 beq.s same
 moveq #1,d7
 lsr.w #1,d0
 lsr.w #1,d1
 move.w d0,d2
 ori.w #$888,d2
 sub.w d1,d2
 andi.w #$888,d2
 lsr.w #3,d2
 move.w d1,d3
 ori.w #$888,d3
 sub.w d0,d3
 andi.w #$888,d3
 lsr.w #3,d3
 add.w d2,d1
 sub.w d3,d1
 add.w d1,d1
 move.w d1,(a1)
same:
 addq.w #2,a1
 dbf d6,color
 rts
"""
(f/'arithmetic.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/arithmetic.asm,{f}/arithmetic.bin'],capture_output=True);assert not p.returncode,p.stdout
body=(f/'arithmetic.bin').read_bytes();assert rom[0x7f000:0x7f000+len(body)]==bytes([255])*len(body);rom[0x7f000:0x7f000+len(body)]=body;struct.pack_into('>HI',rom,t.address('AA_FadePalette'),0x4ef9,0x7f000);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'arithmetic.32x').write_bytes(rom);t.OUT=f;report={}
for variant,path in(('parallel-arithmetic',str(f/'arithmetic.32x')),):
 t.ROM=Path(path)
 for mode in(1,3):
  try:v=t.busy('auto',0,mode,True,30,0)
  except AssertionError as e:v=e.args[0]
  report[variant+str(mode)]=v;print(variant,mode,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
(f/'arithmetic-report.json').write_text(json.dumps(report,indent=2)+'\n')
