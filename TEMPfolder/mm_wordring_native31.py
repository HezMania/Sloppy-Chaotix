import os,sys,struct,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();config=(root/'_inc/MM Config.asm').read_text();wrappers=config[config.index('MM_FindFloorDual:'):config.index('MM_FindFloorDualReference:')];sensors=(root/'_inc/MM Fast Sensors.asm').read_text();equ=' include "Constants.asm"\n include "Variables.asm"\n'+''.join(f'{n} equ ${t.address(n):X}\n'for n in('AngleMap','CollArray1','CollArray2'))
oldcore=t.core

def cache(c):
 base=0xbb40;fgw,bgw,fgh,bgh=[c.word(0x8000+i)for i in(0,2,4,6)];assert fgw<=32 and bgw<=32 and fgh<=16 and bgh<=17
 for i,v in enumerate((fgw*2,bgw*2,bgw<<7,bgh<<7)):c.word(base+i*2,v)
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
for kind in('wordringnative',):
 w=wrappers;src=sensors
 rings=(root/'_inc/MM Ring Floor.asm').read_text();rings=rings.replace('lea (v_lvllayout+8).w,a3','lea ($FFFFBB48).w,a3').replace('lea (v_lvllayout+10).w,a3','lea ($FFFFBB4A).w,a3').replace('move.w -4(a3),d0\n        lsl.w #7,d0','move.w -4(a3),d0').replace('lsr.w #7,d0','lsr.w #6,d0').replace('andi.w #$FF,d0','andi.w #$1FE,d0').replace('move.b (a1,d0.w),d4','move.w (a1,d0.w),d4').replace('        bpl.s MM_RingHeightBlank','        btst #14,d4\n        beq.s MM_RingHeightBlank').replace('        lsl.w #7,d4\n','')
 if kind=='wordringnative':
  w=w.replace('lea (v_lvllayout+8).w,a6','lea ($FFFFBB48).w,a6').replace('lea (v_lvllayout+10).w,a6','lea ($FFFFBB4A).w,a6')
  src=src.replace('move.w (v_lvllayout+6).w,d0\n        lsl.w #7,d0','move.w -4(a6),d0').replace('move.w (v_lvllayout+2).w,d0\n        lsl.w #7,d0','move.w -6(a6),d0')
  for obj in('Floor1','Floor2','Wall1','Wall2'):
   a=src.index('MM_Fast'+obj+'_FG:');z=src.index('MM_Fast'+obj+'_Outside:',a);part=src[a:z];part=part.replace('lsr.w #7,d0','lsr.w #6,d0').replace('andi.w #$FF,d0','andi.w #$1FE,d0').replace('move.b (a1,d0.w),d1','move.w (a1,d0.w),d1').replace('        lsl.w #7,d1\n','');src=src[:a]+part+src[z:]
 stem=root/f'TEMPfolder/mm-wordring-native-{kind}31';asm=equ+' include "_inc/MM Collision Flags.asm"\n'+f''' org $7F000
 jmp (MM_FindFloorDual).l
 jmp (MM_FindWallDual).l
 jmp (NativeLoadLayouts).l
 jmp (MM_RingFloorDist).l
'''+w+src+rings+f'''
NativeLoadLayouts:
 movea.l (a3)+,a0
 lea (v_lvllayout).w,a1
 jsr (${t.address('MM_UnpackWords'):X}).l
 movea.l (a3),a0
 lea (v_loopregions).w,a1
 jsr (${t.address('MM_UnpackWords'):X}).l
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFBB40).w,a1
 move.w (v_lvllayout).w,d0
 add.w d0,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+2).w,d0
 add.w d0,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+2).w,d0
 lsl.w #7,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+6).w,d0
 lsl.w #7,d0
 move.w d0,(a1)+
 lea ($FFFFBBC8).w,a2
 movea.l a2,a6
 move.w (v_lvllayout+4).w,d0
 add.w (v_lvllayout+6).w,d0
 lsl.w #6,d0
 adda.w d0,a6
 moveq #0,d7
plane:
 lea (v_lvllayout+8).w,a3
 adda.w d7,a3
 lea ($FFFFBB48).w,a4
 adda.w d7,a4
 move.w (v_lvllayout+4).w,d6
 tst.w d7
 beq.s planeHeight
 move.w (v_lvllayout+6).w,d6
planeHeight:
 moveq #0,d5
row:
 cmp.w d6,d5
 bhs.s nullRow
 move.w (a3),d0
 beq.s nullRow
 move.w a2,(a4)
 movea.w d0,a5
 moveq #31,d4
cell:
 moveq #0,d0
 move.b (a5)+,d0
 lsl.w #7,d0
 move.w d0,(a2)+
 dbf d4,cell
 bra.s nextRow
nullRow:
 move.w a6,(a4)
nextRow:
 addq.w #4,a3
 addq.w #4,a4
 addq.w #1,d5
 cmpi.w #32,d5
 blo.s row
 addq.w #2,d7
 cmpi.w #4,d7
 blo.s plane
 movea.l a6,a2
 suba.l a5,a5
 moveq #31,d4
vectorCell:
 moveq #0,d0
 move.b (a5)+,d0
 lsl.w #7,d0
 move.w d0,(a2)+
 dbf d4,vectorCell
 movem.l (sp)+,d0-d7/a0-a6
 rts
''';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);pay=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(pay)])=={255};b[0x7f000:0x7f000+len(pay)]=pay;struct.pack_into('>HI',b,t.address('MM_FindFloorDual'),0x4ef9,0x7f000);struct.pack_into('>HI',b,t.address('MM_FindWallDual'),0x4ef9,0x7f006);struct.pack_into('>HI',b,t.address('MM_LoadLayouts'),0x4ef9,0x7f00c);struct.pack_into('>HI',b,t.address('MM_RingFloorDist'),0x4ef9,0x7f012);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');t.core=oldcore;out=root/f'TEMPfolder/mm-wordring-native-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for time in(0,2):
  for mode in(1,3):
   try:print(kind,time,mode,t.busy('auto',0,mode,False,30,time),flush=True)
   except AssertionError as e:print(kind,time,mode,'RESULT',e,flush=True)
os._exit(0)

