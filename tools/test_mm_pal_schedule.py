"""PAL MM input/music execute exactly once per video frame without legacy delay."""
import json,os,struct,subprocess,sys,traceback,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario():
 path=Path(os.environ['MM_TEST_ROM']);raw=path.read_bytes();image=bytearray(raw);joy=address('ReadJoypads');music=address('UpdateMusic');prefix=image[joy:joy+10]
 asm=f''' org $7F800
JoyHook:
 cmpi.b #5,($FFFFFE10).w
 bne.s joyOriginal
 cmpi.b #12,($FFFFF600).w
 bne.s joyOriginal
 addq.l #1,($FF7400).l
joyOriginal:
 dc.b {','.join('$%02X'%v for v in prefix)}
 jmp (${joy+10:X}).l
 org $7F900
MusicHook:
 cmpi.b #5,($FFFFFE10).w
 bne.s musicOriginal
 cmpi.b #12,($FFFFF600).w
 bne.s musicOriginal
 addq.l #1,($FF7404).l
musicOriginal:jmp (${music:X}).l
'''
 name=f'TEMPfolder/mm-pal-schedule-{os.getpid()}';(ROOT/(name+'.asm')).write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 data=(ROOT/(name+'.bin')).read_bytes();assert len(data)<0x300 and image[0x7f800:0x7f800+len(data)]==b'\xff'*len(data);image[0x7f800:0x7f800+len(data)]=data;struct.pack_into('>HI',image,joy,0x4ef9,0x7f800);struct.pack_into('>I',image,address('VBla_Music')+2,0x7f900);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='pal');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480)
 for slot in range(128):
  at=0xd000+slot*74;value=address('TTZ_Return') if slot<32 else 0;c.word(at,value>>16);c.word(at+2,value)
 c.byte(0xf744,1);c.run(3)
 for at in(0x7400,0x7402,0x7404,0x7406):c.word(at,0)
 start=c.word(0xfe04);hold=address('v_jpadhold1')&65535;press=address('v_jpadpress1')&65535;previous=False
 for frame in range(600):
  held=frame%14<7
  if held:c.buttons.add(7)
  else:c.buttons.discard(7)
  c.run(1)
  assert c.word(0x7400)<<16|c.word(0x7402)==frame+1,('Input calls',frame)
  assert c.word(0x7404)<<16|c.word(0x7406)==frame+1,('Music calls',frame)
  assert bool(c.byte(hold)&8)==held and bool(c.byte(press)&8)==(held and not previous),('Input sample latency',frame,c.byte(hold),c.byte(press),held)
  previous=held
 assert (c.word(0xfe04)-start)&65535==600
 return dict(rom_sha256=hashlib.sha256(raw).hexdigest(),region='pal',video_frames=600,native_updates=600,input_samples=600,music_calls=600,same_frame_input_and_press_edges=True,no_double_updates=True)
if __name__=='__main__':
 try:
  report=scenario();(ROOT/'32x/generated/test-mm-pal-schedule.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
