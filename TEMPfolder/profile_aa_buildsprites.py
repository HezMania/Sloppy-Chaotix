import sys,os,struct,subprocess,json,re
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();f=r/'TEMPfolder/aa-buildsprites';f.mkdir(exist_ok=True);rom=bytearray((r/'TEMPfolder/aa-engine4.32x').read_bytes());entry=address('BuildSprites');(f/'prefix.bin').write_bytes(rom[entry:entry+10]);listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
def local(name):return int(re.search(r'^([0-9A-F]{8})[^\n]*'+re.escape(name)+':',listing,re.M)[1],16)
draw,common,visible=map(local,('@drawObject','@commonNative','@setVisible'))
asm=f""" org $7F000
Hook:
 move.l a6,-(sp)
 suba.l a6,a6
 tst.w ($FFFFFE08).w
 bne.s ready
 cmpi.b #12,($FFFFF600).w
 bne.s ready
 movea.w #1,a6
ready:
 bsr.s inner
 movea.l (sp)+,a6
 rts
inner:
 incbin \"TEMPfolder/aa-buildsprites/prefix.bin\"
 jmp (${entry+10:X}).l
 org $7F100
Draw:
 cmpa.w #0,a6
 beq.s native
 btst #6,d4
 bne.s shown
 cmpa.w #$D000,a0
 beq.s shown
 cmpa.w #$D4A0,a0
 beq.s shown
 cmpa.w #$D4EA,a0
 beq.s shown
native:
 jmp (${common:X}).l
shown:
 jmp (${visible:X}).l
"""
(f/'hook.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{f}/hook.asm,{f}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'hook.bin').read_bytes();assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload
struct.pack_into('>HIHH',rom,entry,0x4ef9,0x7f000,0x4e71,0x4e71);struct.pack_into('>HI',rom,draw,0x4ef9,0x7f100);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'candidate.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=f
for act in(0,4):
 try:v=t.busy('auto',act,1,True)
 except AssertionError as e:v=e.args[0]
 print(act+1,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
