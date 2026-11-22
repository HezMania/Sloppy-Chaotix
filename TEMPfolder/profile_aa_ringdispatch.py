import sys,os,struct,subprocess,json,re
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();f=r/'TEMPfolder/aa-ringdispatch';f.mkdir(exist_ok=True);rom=bytearray((r/'TEMPfolder/aa-engine4.32x').read_bytes());entry=address('RingLoss');index=address('RLoss_Index');bounce=address('RLoss_Bounce')
(f/'index.bin').write_bytes(rom[index:index+10])
asm=f""" org ${entry:X}
 cmpi.b #2,5(a0)
 beq.w ${bounce:X}
 jmp ($7F000).l
 org $7F000
 moveq #0,d0
 move.b 5(a0),d0
 lea (${index:X}).l,a1
 move.w Table(pc,d0.w),d1
 jmp (a1,d1.w)
Table: incbin "TEMPfolder/aa-ringdispatch/index.bin"
"""
(f/'hook.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{f}/hook.asm,{f}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'hook.bin').read_bytes();rom[entry:entry+16]=payload[:16];tail=payload[0x7f000-entry:];assert rom[0x7f000:0x7f000+len(tail)]==bytes([255])*len(tail);rom[0x7f000:0x7f000+len(tail)]=tail
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'candidate.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=f
for act in(0,4):
 try:v=t.busy('auto',act,1,True)
 except AssertionError as e:v=e.args[0]
 print(act+1,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
