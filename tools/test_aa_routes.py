"""Execute all57 original AA route programs in the real68000 interpreter."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario():
 em.test_rom=lambda:Path(os.environ.get('AA_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 def long(a,v=None):
  if v is None:return c.word(a)<<16|c.word(a+2)
  c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480)
 for n in range(128):blank(0xd000+n*74)
 for a in (0xd000,0xd4a0):long(a,address('TTZ_Return'))
 c.byte(0xf744,1);c.run(3)
 hook=f''' org $FFFFF5C0
 move.w #1023,d5
loop:
 jsr (${address('AA_RouteStep'):X}).l
 cmpi.b #$FF,d6
 beq.w done
 jsr (${address('SpeedToPos'):X}).l
 addq.w #1,$44(a0)
 dbf d5,loop
 move.b #2,$46(a0)
 bra.w leave
done:
 move.b #1,$46(a0)
leave:
 move.l #${address('TTZ_Return'):X},(a0)
 rts
'''
 path=ROOT/'TEMPfolder/aa-route-probe.asm';path.write_text(hook)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{path},{path.with_suffix(".bin")}'],capture_output=True);assert b'0 error(s)' in p.stdout,p.stdout+p.stderr
 code=path.with_suffix('.bin').read_bytes();assert len(code)<=64
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 programs=json.loads((ROOT/'exports/Amazing Arena/routes.json').read_text());o=0xd000+60*74;checked=[]
 def signed(v):return v-65536 if v&32768 else v
 for name,rows in programs.items():
  blank(o);c.run(2);blank(o);c.word(o+16,0x900);c.word(o+20,0xe00);long(o+0x40,address(name));long(o,0xfff5c0)
  x,y,ticks=0x9000000,0xe000000,0
  for duration,vx,vy in rows:
   if duration>=32768:break
   x=(x+(signed(vx)<<8)*duration)&0xffffffff;y=(y+(signed(vy)<<8)*duration)&0xffffffff;ticks+=duration
  for _ in range(8):
   c.run(1)
   if c.byte(o+0x46):break
  assert c.byte(o+0x46)==1 and c.word(o+0x44)==ticks,(name,'Native route duration',c.byte(o+0x46),c.word(o+0x44),ticks)
  assert (long(o+16),long(o+20))==(x,y),(name,'Exact16.16 destination',hex(long(o+16)),hex(long(o+20)),hex(x),hex(y))
  assert c.byte(0xf600)==12,('Gameplay stopped',name,c.byte(0xf600))
  checked.append(dict(route=name,updates=ticks,destination=[x,y]))
 report=dict(rom_sha256=hashlib.sha256(em.test_rom()).hexdigest(),routes=checked,exact_duration_and_position=True,normal_and_return_paths=True)
 (ROOT/'32x/generated/test-aa-routes.json').write_text(json.dumps(report,indent=2)+'\n');return dict(routes=len(checked),exact_duration_and_position=True,normal_and_return_paths=True)
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
