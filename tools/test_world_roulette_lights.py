"""Continuous physical World roulette, checking original RGB555 icon lights."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1]
def main(time):
 rom=Path(os.environ['WORLD_TEST_ROM']).resolve();em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll')
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xffe8,time);c.word(0xfe10,0x800);c.word(0xfe02,1);c.run(480)
 c.word(0xf700,2540);c.word(0xf704,0);seed_grounded_spawn(c,2700,168)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 wheel=None
 for i in range(900):
  c.run(1)
  wheel=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14),None)
  if wheel and c.word(wheel+0x30)==7:break
 assert wheel and c.word(wheel+0x30)==7,'Roulette never opened'
 report=json.loads((ROOT/'32x/generated/world-render-source.json').read_text());bank=(ROOT/'32x/generated/world-object-bank.bin').read_bytes()
 records=[struct.unpack_from('>5H',bank,report['palette_program']+i*10)for i in range(report['palette_records'])]
 records=[x for x in records if x[4] and x[2]!=x[3]];assert records
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();stage=int(re.search(r'^([0-9A-F]+)[^\n]*\bStageFrame:',listing,re.M)[1],16)&0x3ffff
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
 out=ROOT/f'32x/generated/world-roulette-lights-time{time}';out.mkdir(exist_ok=True)
 visits=[0]*5;history=[];checked=0;last=None;stable=0;seen=set()
 for frame in range(600):
  c.run(1);assert c.word(wheel+0x30)==7,'Roulette stopped without player contact'
  assert c.dll.retro_serialize(buf,n);raw=buf.raw;at=12;chunks={}
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if not length:break
   chunks[kind]=raw[at:at+length];at+=length
  d=chunks[36];key=int.from_bytes(bytes((d[stage+1],d[stage],d[stage+3],d[stage+2])),'big')&65535
  if key==last:stable+=1
  else:stable=0;last=key
  if stable<2:continue
  zone=key&7;mask=key>>3&31
  assert zone==5,('Active roulette does not retain its highlight palette',time,frame,zone,mask)
  lit=(~mask)&31
  if not lit:continue
  assert lit.bit_count()==1,('More than one lit attraction',time,frame,mask)
  chosen=lit.bit_length()-1;palette=struct.unpack('<256H',chunks[38])
  for slot,p0,pu,pc,group in records:
   expected=pc if mask&group else pu
   assert palette[slot]==expected,('Roulette palette',time,frame,chosen,slot,hex(palette[slot]),hex(expected))
   checked+=1
  if not history or history[-1]!=chosen:history.append(chosen);visits[chosen]+=1
  if chosen not in seen:c.save_frame(str(out/f'icon-{chosen}.png'));seen.add(chosen)
 assert seen==set(range(5)) and min(visits)>=2,(time,visits,history)
 if time in(0,2,6):
  step=-1 if time==0 else 1
  assert all(b==(a+step)%5 for a,b in zip(history,history[1:])),history
 result=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),time=time,visits=visits,selection_history=history,original_RGB555_checks=checked,continues_without_input=True,one_highlight_at_a_time=True,reference='Chaotix direct icon palette writes loc_8A7F08 and palette-program-audit.json; pulse geometry unchanged')
 (out/'report.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1])if len(sys.argv)>1 else 2);sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
