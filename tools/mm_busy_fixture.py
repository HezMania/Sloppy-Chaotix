"""One-shot native spawn setup for source-supported MM busy fixtures.

The teleport occurs after a stage has run. Clear and seed the two history rings
and follower AI exactly as Players_LevelInit does, at the next primary callback
boundary, so an interrupted follower callback cannot undo the new spawn. The
original callback is restored before it runs; all measured frames use normal
player physics, AI, terrain, objects and camera updates.
"""
import subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def seed_grounded_spawn(c,x,y):
 original=c.word(0xd000)<<16|c.word(0xd002)
 code=f''' org $FFFFA300
 move.l #${original:X},(a0)
 movem.l d0-d3/d7/a0-a2,-(sp)
 lea ($FFFFD000).w,a1
 moveq #1,d7
actor:
 move.w #{x},$10(a1)
 clr.w $12(a1)
 move.w #{y},$14(a1)
 clr.w $16(a1)
 clr.l $18(a1)
 clr.w $1C(a1)
 move.b #2,$2A(a1)
 lea 1184(a1),a1
 dbf d7,actor
 lea ($FFFFF500).w,a1
 moveq #15,d7
ai:
 clr.l (a1)+
 dbf d7,ai
 lea ($FFFFCB00).w,a1
 lea ($FFFFA600).w,a2
 move.l #${(x<<16)|y:X},d0
 moveq #63,d7
history:
 move.l d0,(a1)+
 clr.l (a2)+
 dbf d7,history
 clr.w ($FFFFF7A8).w
 movem.l (sp)+,d0-d3/d7/a0-a2
 jmp (${original:X}).l
'''
 # Per-process filenames keep parallel fixture workers independent.
 import os
 stem=ROOT/f'TEMPfolder/mm-grounded-setup-{os.getpid()}'
 stem.with_suffix('.asm').write_text(code)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True)
 assert p.returncode==0,p.stdout+p.stderr
 payload=stem.with_suffix('.bin').read_bytes();assert len(payload)<256
 for i,b in enumerate(payload):c.byte(0xa300+i,b)
 c.word(0xd000,0xffff);c.word(0xd002,0xa300)
