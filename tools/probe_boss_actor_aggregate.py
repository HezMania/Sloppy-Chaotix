"""Aggregate actual CB_Actor callback cost; no state saves, no acceptance claim."""
import hashlib,json,os,statistics,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def patched(image):
 image=bytearray(image);target=address('CB_Actor');base=0x95000
 assert image[target:target+8]==bytes.fromhex('48e701824de80008')
 assert image[base:base+1024]==b'\xff'*1024
 source=f''' org ${base:X}
 subq.l #4,sp
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($FFFFFE04).w,d0
 cmp.w ($FFFF7FF0).l,d0
 beq.s SameFrame
 move.w d0,($FFFF7FF0).l
 clr.l ($FFFF7FF2).l
 clr.l ($FFFF7FF6).l
 clr.l ($FFFF7FFA).l
SameFrame:
 move.w ($FFFFFE0E).w,26(sp)
 move.w ($C00008).l,28(sp)
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 jsr Trampoline
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($C00008).l,d0
 addq.w #1,($FFFF7FFA).l
 move.w ($FFFFFE0E).w,d4
 cmp.w 26(sp),d4
 bne.s Skip
 move.w 28(sp),d1
 move.w d0,d2
 move.w d1,d3
 andi.w #$FF,d2
 andi.w #$FF,d3
 cmpi.w #$E4,d2
 blo.s EndH
 subi.w #$2D,d2
EndH:
 cmpi.w #$E4,d3
 blo.s StartH
 subi.w #$2D,d3
StartH:
 lsr.w #8,d0
 lsr.w #8,d1
 cmpi.w #224,d0
 bhs.s Skip
 cmpi.w #224,d1
 bhs.s Skip
 sub.w d1,d0
 bmi.s Skip
 mulu.w #211,d0
 sub.w d3,d2
 ext.l d2
 add.l d2,d0
 add.l d0,($FFFF7FF2).l
 addq.w #1,($FFFF7FF6).l
 cmp.w ($FFFF7FFC).l,d0
 bls.s Finish
 move.w d0,($FFFF7FFC).l
 bra.s Finish
Skip:
 addq.w #1,($FFFF7FF8).l
Finish:
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 addq.l #4,sp
 rts
Trampoline:
 dc.b {','.join('$%02X'%b for b in image[target:target+8])}
 jmp (${target+8:X}).l
'''
 stem=R/f'TEMPfolder/actor-aggregate-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout
 blob=stem.with_suffix('.bin').read_bytes();assert len(blob)<=768
 image[base:base+len(blob)]=blob;image[target:target+6]=struct.pack('>HI',0x4ef9,base)
 end=address('CB_EndFrame');needle=struct.pack('>HI',0x4ef9,end);begin=address('ExecuteObjects');sites=[a for a in range(begin,begin+4096,2)if image[a:a+6]==needle];assert len(sites)==1
 marker=bytes.fromhex('40E748E78040203900FF7FF023C000FF7C00203900FF7FF423C000FF7C04203900FF7FF823C000FF7C08203900FF7FFC23C000FF7C0C4CDF020146DF')+struct.pack('>HI',0x4ef9,end)
 # MOVEM preservesD0/A1; restoreCCR before tail-jumping the original routine.
 image[base+768:base+768+len(marker)]=marker;image[sites[0]:sites[0]+6]=struct.pack('>HI',0x4ef9,base+768)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def main(enc=3):
 original=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=patched(original);em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 request_stage(c,{3:0x304,5:0x604,7:0x800}[enc],encounter=enc)
 for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 c.word(0x7bd0,1);c.word(0x7b80,2)
 c.byte({3:0x7d7a,5:0x7d7c,7:0x7d7b}[enc],1)
 for _ in range(480):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 rows=[];inventory={};last=None;actor_callback=address('CB_Actor')
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 for frame in range(300):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  row=dict(video=frame,native=c.word(0x7c00),ticks=c.word(0x7c02)<<16|c.word(0x7c04),valid=c.word(0x7c06),skipped=c.word(0x7c08),calls=c.word(0x7c0a),longest_ticks=c.word(0x7c0c))
  if row!=last:rows.append(row);last=row
  for a in range(0xd000,0xf500,74):
   callback=ptr(a)
   if callback:
    key=(callback,c.word(a+14)if callback==actor_callback else 0,c.byte(a+8+0x24)if callback==actor_callback else 0)
    inventory[key]=max(inventory.get(key,0),sum(ptr(b)==callback and(callback!=actor_callback or(c.word(b+14),c.byte(b+8+0x24))==key[1:])for b in range(0xd000,0xf500,74)))
 # Keep the largest complete observation for each simulation frame.
 best={}
 for row in rows:
  if row['native']not in best or row['calls']>best[row['native']]['calls']:best[row['native']]=row
 full=[r for r in best.values()if r['valid']==r['calls']and r['calls']>0]
 report=dict(rom_sha256=hashlib.sha256(original).hexdigest(),encounter=enc,approx_H40_ticks_per_line=211,frames=len(best),median_actor_calls=statistics.median(r['calls']for r in full),median_actor_scanlines=statistics.median(r['ticks']/211 for r in full),median_longest_actor_scanlines=statistics.median(r['longest_ticks']/211 for r in full),callbacks=[dict(callback=hex(k[0]),source_class=hex(k[1]),state=k[2],peak=v)for k,v in inventory.items()],samples=list(best.values()),performance_acceptance=False,state_saves=0)
 (R/f'32x/generated/probe-boss-actor-aggregate-{enc}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='samples'}),flush=True)
if __name__=='__main__':
 try:main(*(int(x)for x in sys.argv[1:]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
