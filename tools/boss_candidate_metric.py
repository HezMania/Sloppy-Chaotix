"""Read native collision candidates without altering workload or timing policy."""
def ring_candidates(c,base,index,ring,slots,encounter):
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 count=c.word(base)
 if count!=65535:
  assert count<=96,('Invalid collision candidate count',hex(base),count)
  return dict(coarse=sum(ptr(c.word(base+2+i*2))==ring and c.byte(c.word(base+2+i*2)+0x28)==0x47 for i in range(count)),deferred=False,fullscan_visible=None)
 # MM's protected builder intentionally defers rings with FFFF. Current flash
 # timers may already differ from the preceding builder snapshot, so validate
 # the scene/cache ownership rather than infer an instantaneous timer state.
 assert encounter==1 and c.byte(0xff8d)==1 and c.byte(0xfe10)==5 and c.byte(0x9ffa),('Deferred candidate sentinel outside documented Egg/MM context',encounter,c.byte(0xff8d),c.byte(0xfe10),c.byte(0x9ffa))
 height=c.word(0x9f68+index*2);key=c.word(0x9ff8);expected=((key>>8)if index==0 else(key&255))+38
 assert height==expected,('MM cached ring extent mismatch',index,height,expected)
 anchor=0xa200+index*4;ax=c.word(anchor);ay=c.word(anchor+2)
 visible=[a for a in slots if ptr(a)==ring and c.byte(a+0x28)==0x47 and c.byte(a+4)&128]
 coarse=sum(((ax-c.word(a+16)+46)&65535)<=92 and ((ay-c.word(a+20)+height)&65535)<=height*2 for a in visible)
 return dict(coarse=coarse,deferred=True,fullscan_visible=len(visible))
