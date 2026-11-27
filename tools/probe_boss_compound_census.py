"""No-save compound/part call census; diagnostic only, no production edits."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw)
 for label,base,length,off in(('CB_QueueCompound',0x95400,6,0),('CB_SourceFrame',0x95600,6,2)):
  target=address(label);stolen=bytes(image[target:target+length]);assert raw[base:base+512]==b'\xff'*512
  source=f''' org ${base:X}
 move.w sr,-(sp)
 movem.l d0/a0,-(sp)
 cmpi.b #5,($FFFFFF8D).w
 bne.s Done
 tst.b $10(a6)
 beq.s Done
 move.w a6,d0
 subi.w #$D948,d0
 cmpi.w #7030,d0
 bhi.s Done
 lea ($FF2000+{off}).l,a0
 adda.w d0,a0
 addq.w #1,(a0)
 move.l $10(a6),d0
 andi.l #$00FFFFFF,d0
 cmpi.l #$FF9E9A,d0
 beq.s Dynamic
 cmpi.l #$FF9EB6,d0
 bne.s Done
Dynamic:
 addq.w #1,4(a0)
Done:
 movem.l (sp)+,d0/a0
 move.w (sp)+,ccr
 dc.b {','.join('$%02X'%b for b in stolen)}
 jmp (${target+length:X}).l
'''
  stem=R/f'TEMPfolder/compound-census-{label}-{os.getpid()}';stem.with_suffix('.asm').write_text(source);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
  code=stem.with_suffix('.bin').read_bytes();image[base:base+len(code)]=code;image[target:target+6]=struct.pack('>HI',0x4ef9,base)
  for at in range(target+6,target+length,2):image[at:at+2]=bytes.fromhex('4e71')
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,0x604,encounter=5)
 for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 c.word(0x7bda,1);c.byte(0x7d79,1)
 for _ in range(480):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 for i in range(0x1bc0):c.byte(0x2000+i,0)
 start=c.word(0xfe04)
 for _ in range(300):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 rows=[]
 for i in range(96):
  a=0xd940+i*74;p=0x2000+i*74;calls=c.word(p);pieces=c.word(p+2)
  if calls or pieces:rows.append(dict(native_slot=i+32,source_class=hex(c.word(a+8+0x24)),compound_calls=calls,SourceFrame_calls=pieces,dynamic_compound_calls=c.word(p+4),dynamic_SourceFrame_calls=c.word(p+6),pieces_per_compound=pieces/calls if calls else None))
 report=dict(diagnostic_only=True,production_source_unchanged=True,rom_sha256=hashlib.sha256(raw).hexdigest(),instrumented_sha256=hashlib.sha256(image).hexdigest(),video_frames=300,native_updates=(c.word(0xfe04)-start)&65535,compound_calls=sum(x['compound_calls']for x in rows),SourceFrame_compound_calls=sum(x['SourceFrame_calls']for x in rows),dynamic_compound_calls=sum(x['dynamic_compound_calls']for x in rows),dynamic_SourceFrame_calls=sum(x['dynamic_SourceFrame_calls']for x in rows),rows=rows,no_state_save_load=True,NTSC_not_established=True)
 (R/f'32x/generated/probe-compound-census-5-{hashlib.sha256(raw).hexdigest()[:8]}.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
