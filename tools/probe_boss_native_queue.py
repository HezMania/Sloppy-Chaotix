"""Diagnostic native queue-call HV samples; wrapper overhead is included."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def main(encounter):
 path=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(path.read_bytes());target=address('CB_Queue');needle=struct.pack('>HI',0x4eb9,target);sites=[]
 for a in range(0,len(image)-6,2):
  if image[a:a+6]==needle:image[a:a+6]=struct.pack('>HI',0x4eb9,0x95000);sites.append(a)
 assert sites
 stem=R/f'TEMPfolder/boss-queue-profile-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $95000
 move.w ($C00008).l,($FFFF7FF4).l
 jsr (${target:X}).l
 movem.l d0/a0,-(sp)
 cmpi.w #$5143,($FFFF7FF8).l
 bne.s Done
 movea.l ($FFFF7FF0).l,a0
 move.l a0,d0
 beq.s Done
 move.w ($FFFF7FF4).l,(a0)+
 move.w ($C00008).l,(a0)+
 move.w $12(a6),(a0)+
 move.w $24(a6),(a0)+
 cmpa.l #$FFFF7FD0,a0
 blo.s Save
 lea ($FFFF7C00).l,a0
Save:
 move.l a0,($FFFF7FF0).l
Done:
 movem.l (sp)+,d0/a0
 rts
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<512 and image[0x95000:0x95200]==b'\xff'*512;image[0x95000:0x95000+len(code)]=code
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xff84,1);c.byte(0xffcd,0);c.word(0xff00,0);c.byte(0xff8d,encounter);c.word(0xfe10,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1]);c.word(0xfe02,1)
 settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==120:break
 if settled!=120:
  c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);c.dll.retro_serialize(buf,n);(R/'TEMPfolder/boss-queue-profile-failure.state').write_bytes(buf.raw)
  print('nativePC',hex(struct.unpack_from('<I',buf.raw,81)[0]),flush=True)
 assert settled==120,('entry',settled,c.byte(0xf600),c.byte(0xd005),c.byte(0xff8d))
 c.word(0x7ff0,0xffff);c.word(0x7ff2,0x7c00)
 c.word(0x7ff8,0x5143)
 rows=[]
 for interval in range(8):
  c.run(30)
  for a in range(0x7c00,0x7fd0,8):
   start,end,mode,phase=(c.word(a+i)for i in (0,2,4,6));v0=start>>8;v1=end>>8
   if start and end and 0<=v0<=v1<224:rows.append(dict(start_HV=hex(start),end_HV=hex(end),scanlines=v1-v0,source_mode=mode>>8,bank=mode&255,class_phase=hex(phase)))
 summary={}
 for mode in sorted({x['source_mode']for x in rows}):
  values=[x['scanlines']for x in rows if x['source_mode']==mode];summary[mode]=dict(samples=len(values),mean_scanlines=sum(values)/len(values),peak_scanlines=max(values))
 report=dict(diagnostic_only=True,wrapper_overhead_included=True,rom_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),encounter=encounter,patched_call_sites=list(map(hex,sites)),summary=summary,rows=rows)
 (R/f'TEMPfolder/boss-native-queue-profile-{encounter}.json').write_text(json.dumps(report,indent=2));print(summary)
if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
