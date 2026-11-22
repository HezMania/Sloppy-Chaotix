"""Actual S1 lamp store/retry validates AA power, odd time, early palette and BGM."""
import json,os,struct,re,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_aa_music import instrumented
ROOT=Path(__file__).resolve().parents[1]
def rom():
 image=bytearray(instrumented());base=next((p for p in (0x7fc00,0x87000,0x86000) if image[p:p+0x300]==bytes([255])*0x300),None);assert base is not None
 first,last=address('AA_GetMusic'),address('AA_LoadCheckpointPalette');body=bytes(image[first:last]);folder=ROOT/'TEMPfolder';folder.mkdir(exist_ok=True)
 (folder/f'aa-checkpoint-getmusic-{os.getpid()}.bin').write_bytes(body)
 store=0xd000+120*0x4a
 source=f''' org ${base:X}
MusicHook:
 jsr MusicCopy
 btst #7,($FFFFF600).w
 beq.s musicDone
 move.w d0,($FFFFA884).w
 move.b ($FFFFF600).w,($FFFFA886).w
musicDone:
 rts
MusicCopy:
 incbin "TEMPfolder/aa-checkpoint-getmusic-{os.getpid()}.bin"
 org ${base+0x100:X}
PaletteHook:
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${last:X}).l
 lea ($FFFFFB80).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.w ($FFFFFF98).w,($FFFFA880).w
 move.b #1,($FFFFA882).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
 org ${base+0x200:X}
VBlankHook:
 jsr ($7FF00).l
 tst.b ($FFFFF5C3).w
 beq.s done
 clr.b ($FFFFF5C3).w
 lea (${store|0xffff0000:08X}).w,a0
 jsr (${address('Lamp_StoreInfo'):X}).l
 move.b #1,($FFFFA888).w
done:
 rts
'''
 name=f'TEMPfolder/aa-checkpoint-hooks-{os.getpid()}';(ROOT/(name+'.asm')).write_text(source)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 payload=(ROOT/(name+'.bin')).read_bytes();assert len(payload)<0x300;image[base:base+len(payload)]=payload
 image[first:first+6]=struct.pack('>HI',0x4ef9,base)
 call=struct.pack('>HI',0x4eb9,last);assert image[:base].count(call)==1;at=image[:base].index(call);image[at+2:at+6]=struct.pack('>I',base+0x100)
 struct.pack_into('>I',image,address('VBla_Music')+2,base+0x200)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def scenario(region):
 em.test_rom=rom;em.address=address;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 symbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};data=json.loads((ROOT/'artunc/AA Scenery/source.json').read_text())['stages']
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);results=[]
 for power,time in ((0,3),(1,5)):
  c.word(0xfe30,0);c.word(0xff84,0);c.word(0xff98,0);c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480)
  display=address('DisplaySprite')
  for slot in range(128):
   a=0xd000+slot*0x4a;value=display if not slot else 0;c.word(a,value>>16);c.word(a+2,value)
  c.byte(0xf744,1);c.byte(0xf56c,power);c.word(0xff98,time);c.run(70)
  fixture=0xd000+120*0x4a;c.byte(fixture+0x2c,1);c.word(fixture+16,c.word(0xd010));c.word(fixture+20,c.word(0xd014))
  c.byte(0xf5c3,1);c.run(3);assert c.byte(0xf5c3)==0 and c.byte(0xfe55)==power and c.byte(0xfe56)==time
  # Prove retry restores saved state, rather than accidentally retaining live.
  c.byte(0xf56c,1-power);c.word(0xff98,(time+4)&7);c.byte(0xa882,0);c.word(0xa884,0);c.word(0xfe02,1);c.run(480)
  expected=0x86 if power else 0x85
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2 and c.word(0xfe04)>0,('Retry entry/progress',region,power,c.byte(0xf600),c.byte(0xd005),c.word(0xfe04))
  assert c.word(0xa884)==expected and c.byte(0xa886)==0x8c,('First pre-game song',region,power,c.word(0xa884),c.byte(0xa886))
  assert c.byte(0xa882)==1 and c.word(0xa880)==time,('Early checkpoint time',region,power)
  palette=[c.word(0xa800+i*2) for i in range(64)];original=data[(time&6)//2]['powered' if power else 'dark']
  assert palette==original,('Early checkpoint palette',region,power,[(i,a,b) for i,(a,b) in enumerate(zip(palette,original)) if a!=b][:4])
  assert c.word(0xff98)==time and c.byte(0xf56c)&1==power,('Live restored state',region,power,c.word(0xff98),c.byte(0xf56c))
  assert not c.byte(0xffa6)&4,'Powered checkpoint retried through a dark-to-light fade'
  state=c.snapshot();assert state[symbols['zCurrentTempo']-0x1bf0]==(0x1c if power else 0x25),'Final retry music state'
  results.append(dict(power=power,saved_odd_time=time,first_music=hex(expected),early_64_color_palette_exact=True,live_state_restored=True))
 return dict(region=region,actual_lamp_store_and_retry=True,cases=results)
def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 report={}
 for region in ('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
  report[region]=json.loads(next(s[7:] for s in p.stdout.splitlines() if s.startswith('REPORT ')))
 (ROOT/'32x/generated/test-aa-checkpoint-scenery.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
