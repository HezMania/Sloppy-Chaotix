"""Native checkpoint activation/store and route identity with resident32X mapping."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;P=0xd000;Q=0xd4a0;A=0xd940;B=A+74

def scenario(region='auto'):
 path=t.ROM.resolve();image=path.read_bytes();c=t.core(region,1,0,2)
 for a in range(P,0xf500,74):t.blank(c,a)
 for a in(P,Q):t.long(c,a,t.address('TTZ_Return'));c.byte(a+5,2)
 c.word(P+16,1050);c.word(P+20,1400);c.word(Q+16,1050);c.word(Q+20,1400)
 c.word(0xf700,900);c.word(0xf704,1388);c.word(0xf744,0);c.byte(0xf7c8,0);c.byte(0xfe30,0)
 for addr,x,identity,respawn in((A,1000,1,10),(B,1100,2,11)):
  t.long(c,addr,t.address('Lamppost'));c.word(addr+16,x);c.word(addr+20,1500);c.byte(addr+0x2c,identity);c.byte(addr+0x47,respawn)
 c.run(3)
 for a in(A,B):assert c.byte(a+5)==2 and c.byte(a+0x22)==0 and c.byte(a+4)&0x40,('Checkpoint init/map binding',hex(a),c.byte(a+5),c.byte(a+0x22))
 # Existing S1 activation rectangle is left-inclusive/right-exclusive.
 c.word(P+16,1008);c.word(P+20,1500);c.run(2);assert c.byte(0xfe30)==0,'Right-exclusive activation boundary changed'
 c.word(0xfe20,17);c.byte(0xfe1b,3);c.word(P+16,1007);c.run(2)
 assert c.byte(0xfe30)==1 and c.byte(A+5)==4 and c.byte(A+0x22)==1
 assert c.word(0xfe32)==1000 and c.word(0xfe34)==1500 and c.word(0xfe36)==17 and c.byte(0xfe54)==3,('Lamp store differs',c.word(0xfe32),c.word(0xfe34),c.word(0xfe36),c.byte(0xfe54))
 c.word(P+16,1050);c.word(P+20,1400);c.run(40)
 children=[a for a in range(A,0xf500,74)if(c.word(a)<<16|c.word(a+2))==t.address('Lamppost')and c.byte(a+0x22)==2]
 assert len(children)==1 and c.byte(children[0]+5)==4,'Activated checkpoint crown did not finish its original twirl'
 c.word(P+16,1100);c.word(P+20,1500);c.run(2);assert c.byte(0xfe30)==2
 c.word(P+16,1050);c.word(P+20,1400);c.run(40)
 assert c.byte(A+5)==2 and c.byte(A+0x22)==0,'Previous checkpoint did not return blue'
 stale=[a for a in range(A,0xf500,74)if(c.word(a)<<16|c.word(a+2))==t.address('Lamppost')and c.byte(a+0x22)==2 and c.word(a+0x34)==1000]
 assert not stale,('Previous blue checkpoint retains a red crown overlay',list(map(hex,stale)))
 # Return left, then switch again while that crown is still twirling.
 c.word(P+16,1000);c.word(P+20,1500);c.run(2);assert c.byte(0xfe30)==1
 c.word(P+16,1050);c.word(P+20,1400);c.run(3)
 moving=[a for a in range(A,0xf500,74)if(c.word(a)<<16|c.word(a+2))==t.address('Lamppost')and c.byte(a+5)==6 and c.word(a+0x34)==1000]
 assert moving,'Reverse route did not create a live twirling crown'
 c.word(P+16,1100);c.word(P+20,1500);c.run(2);assert c.byte(0xfe30)==2
 c.word(P+16,1050);c.word(P+20,1400);c.run(3)
 assert not any((c.word(a)<<16|c.word(a+2))==t.address('Lamppost')and c.byte(a+0x22)==2 and c.word(a+0x34)==1000 for a in range(A,0xf500,74)),'Inactive in-progress crown remained visible'
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_activation_edges_preserved=True,native_lamp_store_exact=True,twirl_finishes=True,previous_identity_blue_without_stale_crown=True,reverse_route_and_midtwirl_switch_exact=True)
 (ROOT/f'32x/generated/test-checkpoint-32x-gameplay-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
