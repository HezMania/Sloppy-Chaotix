import os,sys,struct,shutil,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();s=(root/'_inc/MM Fast Sensors.asm').read_text();s=s[s.index('MM_FastFindWall:'):]
equ=' include "Constants.asm"\n include "Variables.asm"\n'+''.join(f'{n} equ ${t.address(n):X}\n'for n in('AngleMap','CollArray2'))
for kind in('base','adjacent'):
 body=s
 if kind=='adjacent':
  first='bsr.w\tMM_FastFindWall2';assert body.count(first)==2;body=body.replace(first,'bsr.w MM_Wall2Forward',1);body=body.replace(first,'bsr.w MM_Wall2Backward',1)
  for direction,op in(('Forward','adda'),('Backward','suba')):
   body+=f'''\nMM_Wall2{direction}:
 cmpa.w #16,a3
 beq.s @step
 cmpa.w #-16,a3
 bne.w MM_FastFindWall2
@step:
 move.w d3,d0
 andi.w #$70,d0
 beq.w MM_FastFindWall2
 cmpi.w #$70,d0
 beq.w MM_FastFindWall2
 tst.w d7
 beq.s @reuse
 move.w (v_lvllayout+6).w,d0
 lsl.w #7,d0
 cmp.w d0,d2
 bhs.w MM_FastFindWall2
 move.w (v_lvllayout+2).w,d0
 lsl.w #7,d0
 cmp.w d0,d3
 bhs.w MM_FastFindWall2
@reuse:
 move.w a3,d0
 asr.w #3,d0
 {op}.w d0,a1
 bra.w MM_FastWall2_Raw
'''
 stem=root/f'TEMPfolder/mm-wall2-{kind}31';stem.with_suffix('.asm').write_text(equ+' org $7F000\n'+body);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_FastFindWall'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');out=root/f'TEMPfolder/mm-wall2-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for time in(0,2):
  for mode in(1,3):
   try:print(kind,time,mode,t.busy('auto',0,mode,False,30,time),flush=True)
   except AssertionError as e:print(kind,time,mode,'RESULT',e,flush=True)
os._exit(0)
