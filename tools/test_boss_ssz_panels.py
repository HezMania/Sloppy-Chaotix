"""Actual native/SH2 SSZ one-record panels versus original vertex expansion."""
import hashlib,json,os,struct,subprocess,sys,traceback
import test_boss_compact_rect as q
from test_32x_sonic import rom_bytes
from test_ring_loss import RenderState
t=q.t

def main():
 c,a,state=q.open_fixture('ssz',False)
 stem=t.ROOT/f'TEMPfolder/ssz-panels-{os.getpid()}'
 source=f''' org $FFFFA300
 movem.l d7/a0/a6,-(sp)
 move.w ($FFFFF700).w,-(sp)
 move.w ($FFFFF704).w,-(sp)
 move.w ($FFFFA480).w,($FFFFF700).w
 move.w ($FFFFA482).w,($FFFFF704).w
 lea 8(a0),a6
 jsr (${t.addr('CB_loc_8B4082'):X}).l
 tst.b ($FFFF9CB6).w
 bne.s New
 jsr (${t.addr('CB_SSZPanelVerticesOriginal'):X}).l
 move.w #$2000,d3
 jsr (${t.addr('CB_QueuePolygon'):X}).l
 bra.s Done
New: jsr (${t.addr('CB_Queue'):X}).l
Done:
 move.w (sp)+,($FFFFF704).w
 move.w (sp)+,($FFFFF700).w
 movem.l (sp)+,d7/a0/a6
 rts
'''
 stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 table=rom_bytes(t.ROM.read_bytes(),t.addr('CB_unk_9D303E'),72)
 slot=json.loads((t.OUT/'boss-ssz-render-source.json').read_text())['source_color_map']['121']
 def s16(v):return (v+32768)%65536-32768
 def draw(index,xy,initial,new,camera):
  for off in range(64):c.byte(a+off,0)
  c.word(a+4,0x8080);c.word(a+6,0x110);c.word(a+0x24,0x204 if initial else 0x206);c.word(a+0x26,index*6)
  if not initial:
   dims,ox,oy=struct.unpack_from('>Hhh',table,index*6)
   c.word(a+0x22,dims);c.word(a+0x18,ox);c.word(a+0x1c,oy)
   c.word(a+8,xy[0]);c.word(a+12,xy[1]);t.lng(c,a+0x10,0x379);c.word(a+0x20,0x203)
  c.word(0xa480,camera[0]);c.word(0xa482,camera[1])
  c.byte(0x9cb6,new);first=state.sample()[0]
  for n in range(180):
   c.run(1)
   if n>=12 and (state.sample()[0]-first)&0xffffffff>=3:break
  else:
   chunks=t.state_chunks(c)
   for key in (26,29,36):
    (t.OUT/f'ssz-panel-failure-{key}.bin').write_bytes(chunks[key])
   count=c.word(t.addr('v_mars_objectcount')&65535)
   raise AssertionError(('stalled',index,xy,initial,new,count,
                         bytes(c.byte(0xc800+i) for i in range(24)).hex(),
                         c.word(0x7b82),c.word(0x7bac),
                         hex(struct.unpack_from('<I',state.buffer.raw,81)[0]),
                         c.word(t.addr('v_mars_objectdirty')&65535),
                         c.word(t.addr('v_mars_objectprevious')&65535)))
  logical=bytes(c.byte(a+i) for i in range(48))
  if not new:
   camx,camy=map(s16,camera)
   w,h,ox,oy=struct.unpack_from('>bbhh',table,index*6)
   bx=s16(c.word(a+8));by=s16(c.word(a+12))
   x=s16(bx+ox-camx);y=s16(by+oy-camy)
   vertices=(x,y,s16(x+w),y,s16(x+w),s16(y+h),x,s16(y+h))
   actual=tuple(s16(c.word(a+0x30+i*2)) for i in range(8))
   assert actual==vertices,(index,xy,actual,vertices)
  return q.read_frame(c),logical
 count=0
 for initial in (False,True):
  for xy in ((256,272),(160,112),(-20,112),(319,223),(32760,-32760),(-32760,32760)):
   if initial and xy!=(256,272):continue
   for camera in ((0,0),(96,160),(-32760,32760)):
    for index in range(12):
     old,fields=draw(index,xy,initial,0,camera);new,newfields=draw(index,xy,initial,1,camera)
     assert fields==newfields,('logical state changed',index,xy,initial,camera)
     assert old==new,('pixels/CLUT changed',index,xy,initial,camera,sum(x!=y for x,y in zip(old[0],new[0])))
     if not initial and xy==(256,272):
      assert slot in old[0],('visible original panel absent',index,slot)
     count+=1
 report=dict(passed=True,cases=count,pixels=count*320*224,all_twelve=True,initialization=True,signed_word_wrap=True,native_camera_roundtrips=3,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),performance_acceptance=False)
 (t.OUT/'test-boss-ssz-panels.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

