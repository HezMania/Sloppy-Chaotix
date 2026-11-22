import os,sys,struct,subprocess,re
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
from build_ring_loss_velocities import velocities
r=Path.cwd();f=r/'TEMPfolder/aa-launch-table';f.mkdir(exist_ok=True);rom=bytearray((r/'TEMPfolder/aa-engine9.32x').read_bytes());a=address('RLoss_Count');b=address('RLoss_Bounce');part=bytes(rom[a:b]);init=a+part.index(bytes.fromhex('383c028860'));makerings=init+6+struct.unpack_from('>b',rom,init+5)[0];calc=a+part.index(bytes.fromhex('4a446b'));end=a+part.index(bytes.fromhex('4442444451cd'))+4
asm=f""" org $7F000
 lea ($7F100).l,a3
 jmp (${makerings:X}).l
 org $7F100
"""+''.join(' dc.w $%04X,$%04X\n'%v for v in velocities())+""" org $7F200
 move.l (a3)+,$18(a1)
"""
(f/'hook.asm').write_text(asm);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{f}/hook.asm,{f}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'hook.bin').read_bytes();assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',rom,init,0x4ef9,0x7f000);replacement=payload[0x200:0x204];assert replacement.hex()=='235b0018',replacement.hex();rom[calc:end]=replacement+struct.pack('>Hh',0x6000,end-(calc+6))+bytes.fromhex('4e71')*((end-calc-8)//2)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(f/'candidate.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=f
for act in(0,4):
 try:v=t.busy('auto',act,1,True)
 except AssertionError as e:v=e.args[0]
 print(act+1,v['gameplay_updates'],v['presented_frames'],v['longest_renderer_hold'],v['first64_updates'],flush=True)
