import os,sys,struct,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();s=(root/'_inc/MM Config.asm').read_text();w=s[s.index('MM_FindWallDual:'):s.index('MM_FindFloorDualReference:')];sensors=(root/'_inc/MM Fast Sensors.asm').read_text();sensors=sensors[sensors.index('MM_FastFindWall:'):];equ=' include "Constants.asm"\n include "Variables.asm"\n'+''.join(f'{n} equ ${t.address(n):X}\n'for n in('AngleMap','CollArray2'))
for kind in('base','thin'):
 wrapper=w
 if kind=='thin':
  wrapper=w[:w.index('        move.b (a4),d7')]+'''        move.b (a4),d7
        move.w d7,-(sp)
        moveq #0,d7
        bsr.w MM_FastFindWall
        move.w d1,-(sp)
        move.b (a4),d7
        move.w d7,-(sp)
        move.b 5(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        lea (v_lvllayout+10).w,a6
        moveq #-1,d7
        bsr.w MM_FastFindWall
        cmp.w 2(sp),d1
        blt.s @background
        move.w 2(sp),d1
        move.b 1(sp),(a4)
@background:
        addq.l #6,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
'''
 stem=root/f'TEMPfolder/mm-wallthin-{kind}31';stem.with_suffix('.asm').write_text(equ+' org $7F000\n jmp (MM_FindWallDual).l\n'+wrapper+sensors);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(raw);payload=stem.with_suffix('.bin').read_bytes();assert set(b[0x7f000:0x7f000+len(payload)])=={255};b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_FindWallDual'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');out=root/f'TEMPfolder/mm-wallthin-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for time in(0,2):
  for mode in(1,3):
   try:print(kind,time,mode,t.busy('auto',0,mode,False,30,time),flush=True)
   except AssertionError as e:print(kind,time,mode,'RESULT',e,flush=True)
os._exit(0)
