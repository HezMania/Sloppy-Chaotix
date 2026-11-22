import os,sys,struct,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();config=(root/'_inc/MM Config.asm').read_text();wrappers=config[config.index('MM_FindFloorDual:'):config.index('MM_FindFloorDualReference:')];sensors=(root/'_inc/MM Fast Sensors.asm').read_text();equ=' include "Constants.asm"\n include "Variables.asm"\n'+''.join(f'{n} equ ${t.address(n):X}\n'for n in('AngleMap','CollArray1','CollArray2'))
oldcore=t.core

def cache(c):
 base=0xbb40;fgw,bgw,fgh,bgh=[c.word(0x8000+i)for i in(0,2,4,6)];assert fgw<=32 and bgw<=32 and fgh<=16 and bgh<=17
 for i,v in enumerate((fgw*2,bgw*2,fgh,bgh)):c.word(base+i*2,v)
 cursor=base+136;null=cursor+(fgh*32+bgh*32)*2;assert null+64<=0xc700
 for x in range(32):c.word(null+x*2,raw[x]<<7)
 for side,(w,h)in enumerate(((fgw,fgh),(bgw,bgh))):
  for y in range(32):
   old=c.word(0x8008+y*4+side*2)
   if y<h and old:
    c.word(base+8+y*4+side*2,cursor)
    for x in range(32):c.word(cursor+x*2,c.byte(old+x)<<7 if x<w else 0)
    cursor+=64
   else:c.word(base+8+y*4+side*2,null)
 assert cursor==null
 c.word(0xa3ec,0x4d4d)
 return c
for kind in('blankchunks',):
 w=wrappers;src=sensors
 for dimension,pos,adjust in(('Floor','d2','adda.w a3,a1'),('Wall','d3','move.w a3,d0\n asr.w #3,d0\n adda.w d0,a1')):
  prefix='MM_Fast'+dimension+'1';old='        bra.s '+prefix+'_Raw';assert src.count(old)==1;src=src.replace(old,'        cmpi.w #$4000,d1\n        blo.w MM_Blank'+dimension+'Chunk\n'+old)
  src+=f'''
MM_Blank{dimension}Chunk:
 cmpi.w #{12 if dimension=='Floor' else 13},d5
 bne.w {prefix}_Raw
 cmpa.w #16,a3
 beq.s @step
 cmpa.w #-16,a3
 bne.w {prefix}_Raw
@step:
 move.w {pos},d0
 andi.w #$70,d0
 beq.w {prefix}_Raw
 cmpi.w #$70,d0
 beq.w {prefix}_Raw
 {adjust}
 clr.w d4
 move.w {pos},d0
 andi.w #15,d0
 moveq #31,d1
 sub.w d0,d1
 rts
'''
 stem=root/f'TEMPfolder/mm-blankclass-{kind}31';asm=equ+' org $7F000\n jmp (MM_FindFloorDual).l\n jmp (MM_FindWallDual).l\n'+w+src;stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);pay=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(pay)])=={255};b[0x7f000:0x7f000+len(pay)]=pay;struct.pack_into('>HI',b,t.address('MM_FindFloorDual'),0x4ef9,0x7f000);struct.pack_into('>HI',b,t.address('MM_FindWallDual'),0x4ef9,0x7f006);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');t.core=oldcore;out=root/f'TEMPfolder/mm-blankclass-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for time in(0,2):
  for mode in(1,3):
   try:print(kind,time,mode,t.busy('auto',0,mode,False,30,time),flush=True)
   except AssertionError as e:print(kind,time,mode,'RESULT',e,flush=True)
os._exit(0)

