"""Actual MM placement frontier, phase persistence and no immediate respawn."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]
def scenario(region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();c=t.core(region,1,0,2);p=0xd000
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 for a in(p,p+16*74):t.long(c,a,t.address('TTZ_Return'))
 c.byte(0xf744,1);c.run(4)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 code=t.address('MM_Obj0E0');anchor=(1854,1235)
 def matches():return[a for a in range(0xd940,0xf500,74)if pointer(a)==code and(c.word(a+0x34),c.word(a+0x36))==anchor]
 def camera(x,y,force=False):
  c.word(0xf700,x);c.word(0xf704,y)
  if force:c.word(0xf76e,65535);c.word(0xf5b4,65535)
  c.run(2)
 camera(anchor[0]-160,anchor[1]+120,True)
 assert not matches(),('Source top outside strip spawned enemy',matches())
 # A source-entering point must activate before reaching the viewport, with
 # the64px native loader frontier (no artificial rescan between these steps).
 appeared=None
 for y in range(anchor[1]+160,anchor[1]-1,-1):
  camera(anchor[0]-160,y)
  if matches():appeared=y;break
 assert appeared is not None and 49<=appeared-anchor[1]<=112,('Late source frontier',appeared,anchor)
 live=matches();assert len(live)==1;slot=live[0];phase=c.word(slot+0x30);native=c.word(0xfe04)
 # Force legitimate source-cell rescans while the origin remains active.
 for x in (anchor[0]-224,anchor[0]-160,anchor[0]-96,anchor[0]-160):
  camera(x,anchor[1]+64,True);assert matches()==[slot],('Duplicate or replaced active placement',matches(),slot)
 delta=(c.word(0xfe04)-native)&65535
 assert(c.word(slot+0x30)-phase)&65535==delta,('Animation reset during rescan',phase,c.word(slot+0x30),delta)
 # Origin and current shareY for the straight flyer. Once both leave source
 # top, repeated native scans in the old wider strip must not resurrect it.
 camera(anchor[0]-160,anchor[1]+120,True)
 for x in(anchor[0]-224,anchor[0]-160,anchor[0]-96,anchor[0]-160):
  camera(x,anchor[1]+120,True);assert not matches(),('Immediate source-outside respawn',matches(),x)
 assert c.word(0xf778)==0xffc0,('MM cached64px scanmask',hex(c.word(0xf778)))
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),source_anchor=anchor,activation_above_viewport_pixels=appeared-anchor[1],same_placement_phase_preserved=True,no_immediate_respawn_in_legacy_strip=True,mm_frontier64=True)
 (ROOT/f'32x/generated/test-mm-spawn-lifetime-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
