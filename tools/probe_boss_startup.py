"""ROM-only startup state observer; never a Fusion fix or NTSC proof.

Actual native VBlank reads COMM0..14 and ownership controls into boss-only RAM.
No source/gameplay state is changed;7E00..7E7F is diagnostic storage only.
"""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
STAGES={1:0x504,2:0x204,3:0x304,4:0x404,5:0x604,6:0x800,7:0x800}
def main(enc):
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();at=address('Mars_VBlank');assert raw[at:at+6]==bytes.fromhex('303900a1512a')
 base=0x95400;assert raw[base:base+1024]==b'\xff'*1024
 fields=[('owner',0xf5aa,2),('cold_phase',0xf5af,1),('mode',0x7b82,2),('mode_request',0x7b80,2),('transport',0x7baa,2),('fault',0x7bac,2),('fifo_phase',0x7be0,2),('fifo_cursor',0x7be2,2),('main_enable',0x7d79,1),('main_progress',0x7d78,1),('fifo_slot',0x7bdc,4),('captured',0x7bb0,4),('presented',0x7bb4,4),('native_updates',0xfe04,2),('frame_count',0xfe0e,2)]
 # Addresses are pinned against the matching ABI, rather than guessed aliases.
 names={'transport':'BPN_TransportCommand','fault':'BPN_Fault','fifo_phase':'BPN_FifoPhase','fifo_cursor':'BPN_FifoCursor','captured':'BPN_CapturedCount','presented':'BPN_PresentedCount'}
 listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
 fields=[(k,(int(re.search(r'='+r'([0-9A-F]{8})\s+'+names[k]+r' equ',listing)[1],16)&65535)if k in names else a,s)for k,a,s in fields]
 code=f''' org ${base:X}
 move.w sr,-(sp)
 movem.l d0/a0-a1,-(sp)
 cmpi.b #12,($FFFFF600).w
 bne.w Done
 cmpi.b #1,($FFFFFF8D).w
 blo.w Done
 cmpi.b #7,($FFFFFF8D).w
 bhi.w Done
 addq.w #1,($FFFF7E00).l
 lea ($FFFF7E04).l,a0
 lea ($A15120).l,a1
 moveq #7,d0
CopyCOMM: move.w (a1)+,(a0)+
 dbf d0,CopyCOMM
'''
 offsets={};off=0x7e14
 for k,a,s in fields:
  offsets[k]=off
  code+=f' moveq #0,d0\n move.{"bwl"[(1,2,4).index(s)]} (${0xffff0000|a:X}).l,d0\n move.l d0,(a0)+\n';off+=4
 code+=''' move.l #$42535430,($FFFF7E7C).l
 addq.w #1,($FFFF7E00).l
Done: movem.l (sp)+,d0/a0-a1
 move.w (sp)+,ccr
 move.w ($A1512A).l,d0
 rts
'''
 stem=R/f'TEMPfolder/startup-observer-{enc}';stem.with_suffix('.asm').write_text(code)
 q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout+q.stderr
 blob=stem.with_suffix('.bin').read_bytes();assert len(blob)<1024
 image=bytearray(raw);image[base:base+len(blob)]=blob;struct.pack_into('>HI',image,at,0x4eb9,base);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 rom=stem.with_suffix('.32x');rom.write_bytes(image);em.test_rom=lambda:bytes(image)
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons={3};c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,STAGES[enc],encounter=enc)
 rows=[];last=None
 for frame in range(600):
  c.run(1);v=c.word(0x7e00)
  if v&1:continue
  row={k:sum(c.byte(offsets[k]+j)<<(8*(3-j))for j in range(4))for k,a,s in fields};row['comm']=[c.word(0x7e04+2*j)for j in range(8)]
  if c.word(0x7e00)!=v:continue
  key=tuple(row[k]for k in('cold_phase','owner','mode','transport','fault','fifo_phase'))
  if key!=last:rows.append(dict(video=frame,**row));last=key
 rows.append(dict(video='final',**row))
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();state=C.create_string_buffer(size);assert c.dll.retro_serialize(state,size);stem.with_suffix('.state').write_bytes(state.raw)
 report=dict(marker='BST0 atFF7E7C',base_sha256=hashlib.sha256(raw).hexdigest(),diagnostic_sha256=hashlib.sha256(image).hexdigest(),diagnostic_rom=str(rom),snapshot_ram='FF7E00..FF7E7F',offsets=offsets,encounter=enc,events=rows,pico_only=True,Fusion_not_verified=True,NTSC_not_tested=True,production_source_unchanged=True)
 (R/f'32x/generated/probe-startup-{enc}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
