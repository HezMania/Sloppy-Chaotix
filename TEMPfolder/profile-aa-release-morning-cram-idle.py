import os,sys,struct,subprocess,re
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
from build_ring_loss_velocities import velocities
r=Path.cwd();f=r/'TEMPfolder/aa-cram-idle';f.mkdir(exist_ok=True);rom=bytearray((r/'TEMPfolder/aa-release.32x').read_bytes());text=Path(os.environ['ENGINE_TEST_LISTING']).read_text();section=text[text.index('VBla_08:'):];m=re.search(r'^([0-9A-F]{8})[^\n]*writeCRAM\s+v_pal_dry',section,re.M);entry=int(m[1],16);end=entry+36;(f/'cram.bin').write_bytes(rom[entry:end])
asm=f""" org $7F000
 lea ($C00004).l,a5
 cmpi.b #4,($FFFFFE10).w
 bne.s upload
 cmpi.b #12,($FFFFF600).w
 bne.s upload
 btst #2,($FFFFFFA6).w
 beq.s upload
 cmpi.b #8,($FFFFFFA7).w
 beq.s upload
 jmp (${end:X}).l
upload:
 incbin \"TEMPfolder/aa-cram-idle/cram.bin\"
 jmp (${end:X}).l
"""
(f/'hook.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{f}/hook.asm,{f}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'hook.bin').read_bytes();assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',rom,entry,0x4ef9,0x7f000)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'candidate.32x').write_bytes(rom)
palette=address('AA_PaletteCycle');calls=palette+20;assert rom[calls:calls+2]==bytes.fromhex('6100')
asm2=f""" org $7F200
 btst #2,($FFFFFFA6).w
 beq.s normal
 cmpi.b #1,($FFFFFFA7).w
 beq.s normal
 subq.b #1,($FFFFFFA7).w
 rts
normal:
 jsr (${address('AA_GetScenery'):X}).l
 jsr (${address('AA_InitScenery'):X}).l
 jmp (${calls+8:X}).l
"""
(f/'cpu-hook.asm').write_text(asm2);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{f}/cpu-hook.asm,{f}/cpu-hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload2=(f/'cpu-hook.bin').read_bytes();assert rom[0x7f200:0x7f200+len(payload2)]==bytes([255])*len(payload2);rom[0x7f200:0x7f200+len(payload2)]=payload2;struct.pack_into('>HIH',rom,calls,0x4ef9,0x7f200,0x4e71);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'combined-candidate.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=f
for mode in(1,3):
 try:v=t.busy('auto',0,mode,True,30,0)
 except AssertionError as e:v=e.args[0]
 print(mode,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
