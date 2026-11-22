"""Actual SSZ panel batches versus original vertices, including draw barriers."""
import hashlib,json,os,struct,subprocess,sys,traceback
import test_boss_compact_rect as q
t=q.t

def main():
 c,a,state=q.open_fixture('ssz',False)
 stem=t.ROOT/f'TEMPfolder/ssz-panel-batches-{os.getpid()}'
 source=f''' org $FFFFA300
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 cmpi.w #$110,6(a6)
 bne.s Queue
 jsr (${t.addr('CB_loc_8B4082'):X}).l
 tst.b ($FFFF9CB6).w
 bne.s Queue
 jsr (${t.addr('CB_SSZPanelVerticesOriginal'):X}).l
 move.w #$2000,d3
 jsr (${t.addr('CB_QueuePolygon'):X}).l
 bra.s Done
Queue: jsr (${t.addr('CB_Queue'):X}).l
Done: movem.l (sp)+,d7/a0/a6
 rts
'''
 stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 table=t.ROM.read_bytes()[t.addr('CB_unk_9D303E'):t.addr('CB_unk_9D303E')+72]
 def draw(items,new):
  for n in range(24):
   for off in range(74):c.byte(0xd940+n*74+off,0)
  addresses=[]
  for n,item in enumerate(items):
   obj=0xd940+n*74;src=obj+8;addresses.append(src)
   t.lng(c,obj,t.addr('CB_Actor'));c.word(src+4,0x8080)
   if isinstance(item,int):
    dims,ox,oy=struct.unpack_from('>Hhh',table,item*6)
    c.word(src+6,0x110);c.word(src+0x24,0x206);c.word(src+0x26,item*6)
    c.word(src+0x22,dims);c.word(src+0x18,ox);c.word(src+0x1c,oy)
    c.word(src+8,256);c.word(src+12,272);t.lng(c,src+0x10,0x379);c.word(src+0x20,0x203)
   else:
    # Same-depth foreground rectangle: a real packet barrier between panels.
    c.byte(src+0x12,3);c.byte(src+0x13,34);c.byte(src+0x21,3)
    for i,(x,y) in enumerate(((100,50),(230,50),(230,180),(100,180))):
     c.word(src+0x30+i*4,x);c.word(src+0x32+i*4,y)
  c.byte(0x9cb6,new);first=state.sample()[0]
  for n in range(240):
   c.run(1)
   if n>=12 and (state.sample()[0]-first)&0xffffffff>=3:break
  else:raise AssertionError(('batch stalled',items,new))
  # C800 may be midway through the next actor pass at the video boundary.
  # Inspect the captured immutable GPU list, not that live producer buffer.
  ram=t.swapped(t.state_chunks(c)[36])
  count=struct.unpack_from('>I',ram,state.labels['ObjectFrameCount'])[0]
  records=[struct.unpack_from('>3H',ram,state.labels['ObjectFrame']+i*6)for i in range(count)]
  fields=[bytes(c.byte(src+i)for i in range(48))for src in addresses]
  return q.read_frame(c),fields,records
 cases=[list(range(11,-1,-1)),list(range(12)),[0],[11],[0,11],[3,3,3],[],[0,'barrier',1],list(range(11,5,-1))+['barrier']+list(range(5,-1,-1)),['barrier']+list(range(12)),list(range(12))+['barrier']]
 cases += [[i for i in range(12) if mask>>i&1] for mask in (0x555,0xaaa,0x801,0x124,0xf00,0x00f)]
 checked=0
 for items in cases:
  old,fields,_=draw(items,0);new,newfields,records=draw(items,1)
  assert fields==newfields,('batch logical source changed',items,[(n,i,x,y)for n,(xs,ys)in enumerate(zip(fields,newfields))for i,(x,y)in enumerate(zip(xs,ys))if x!=y][:20])
  assert old==new,('batch framebuffer/CLUT mismatch',items,sum(x!=y for x,y in zip(old[0],new[0])))
  if items==list(range(11,-1,-1)):
   assert len(records)==2 and records[-1]==(0xfff,0,0xe462),('canonical panels did not compact',records)
  assert len(records)<=128
  checked+=1
 report=dict(passed=True,cases=checked,pixels=checked*320*224,full_CLUT=True,original_native_vertex_reference=True,barriers=True,subsets_duplicates_reordered=True,canonical_batch_verified=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),performance_acceptance=False)
 (t.OUT/'test-boss-ssz-panel-batches.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
