"""Actual lamp save/retry checks CTTZ time, early palette, background and fresh atlas."""
import functools,hashlib,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_cttz_music import instrumented
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(address)
def rom():
 image=bytearray(instrumented());listing=Path(os.environ.get('ENGINE_TEST_LISTING',ROOT/'sonic32x.lst')).read_text();m=re.search(r'^([0-9A-F]{8})[^\n]*dcb.b \$3D3B00-\*,\$FF',listing,re.M);assert m; base=(int(m[1],16)+15)&~15;assert base+0x300<=0x3d3b00 and image[base:base+0x300]==b'\xff'*0x300
 target=address('CTTZ_LoadAnimationAtlas');store=0xd000+120*74
 source=f''' org ${base:X}
AtlasHook:
 jsr (${target:X}).l
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFFB80).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copyPal:
 move.l (a0)+,(a1)+
 dbf d0,copyPal
 move.w ($FFFFFFD6).w,($FFFFA8A0).w
 move.w ($FFFFF708).w,($FFFFA8A2).w
 move.w ($FFFFF70C).w,($FFFFA8A4).w
 move.b ($FFFFFF9F).w,($FFFFA8A8).w
 move.b #1,($FFFFA8A6).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
 org ${base+0x180:X}
VBlankHook:
 jsr ($7FF00).l
 tst.b ($FFFFF5C3).w
 beq.s done
 clr.b ($FFFFF5C3).w
 lea (${store|0xffff0000:08X}).w,a0
 jsr (${address('Lamp_StoreInfo'):X}).l
 move.b #1,($FFFFA8A7).w
done:
 rts
'''
 name=f'TEMPfolder/cttz-checkpoint-hooks-{os.getpid()}';(ROOT/(name+'.asm')).write_text(source);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 raw=(ROOT/(name+'.bin')).read_bytes();assert len(raw)<0x300;image[base:base+len(raw)]=raw
 call=struct.pack('>HI',0x4eb9,target);assert image.count(call)==2 # original stage call plus probe's call
 at=image[:base].index(call);struct.pack_into('>I',image,at+2,base);struct.pack_into('>I',image,address('VBla_Music')+2,base+0x180);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def scenario(region):
 em.test_rom=rom;em.address=address;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);source=json.loads((ROOT/'artunc/CTTZ Scenery/source.json').read_text());cases=[]
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for s in source['stages']:
  level,time=s['level'],s['time'];c.word(0xfe30,0);c.word(0xff84,0);c.word(0xffd6,time*2);c.word(0xfe10,0x600+level-1);c.word(0xfe02,1);c.run(480)
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xf744,1);c.word(0xf708,0);c.word(0xf70c,c.word(0xf704)//5);lamp=0xd000+120*74;c.byte(lamp+0x2c,1);c.word(lamp+16,c.word(0xd010));c.word(lamp+20,c.word(0xd014));c.byte(0xf5c3,1);c.run(1)
  assert c.byte(0xa8a7)==1 and c.byte(0xfe30)==1;bg=[c.word(0xfe44),c.word(0xfe46)]
  c.word(0xf708,5000);c.word(0xf70c,5000);c.byte(0x9fea,255);c.byte(0x9feb,8);c.byte(0x9fec,8);c.byte(0xa8a6,0);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Retry entry',level,time)
  assert c.byte(0xa8a6)==1 and c.word(0xa8a0)==time*2,('Early time',level,time)
  assert[c.word(0xa8a2),c.word(0xa8a4)]==bg,('Early BG',level,time,bg,[c.word(0xa8a2),c.word(0xa8a4)])
  assert[c.word(0xa800+i*2)for i in range(64)]==s['palette'],('Early original palette',level,time)
  assert c.byte(0xff9f)==1 and bytes(c.byte(0x9000+i)for i in range(2048))==(ROOT/'artunc/CTTZ Scenery/Animation Pixels.bin').read_bytes()
  assert c.byte(0x9fea)==1 and c.byte(0x9feb)==0 and c.byte(0x9fec)==0,('Stale source flags survived retry',level,time,[c.byte(a)for a in(0x9fea,0x9feb,0x9fec)],c.byte(0xffa6))
  cases.append(dict(level=level,time=time,early_palette64_exact=True,early_background_exact=True,fresh_direction_and_flags=True,resident_atlas_exact=True))
 report=dict(region=region,status='PASS',rom_sha256=hashlib.sha256(Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x')).read_bytes()).hexdigest(),actual_lamp_store_retry=True,cases=cases);(ROOT/f'32x/generated/test-cttz-checkpoint-scenery-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)


