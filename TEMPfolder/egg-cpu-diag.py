import sys,os
sys.path.insert(0,'tools');import test_egg_barrier as t
for name in ['MM_AnimateEarly','BuildCollisionCandidates','BuildSprites']:
 b=bytearray(t.ROM.read_bytes());a=t.addr(name);b[a:a+2]=b'\x4e\x75';b[0x18e:0x190]=(sum(int.from_bytes(b[i:i+2],'big')for i in range(512,len(b),2))&65535).to_bytes(2,'big');p=t.ROOT/'TEMPfolder/egg-diag.32x';p.write_bytes(b);t.ROM=p
 try:t.busy(1)
 except AssertionError as e:print(name,repr(e),flush=True)
 t.ROM=t.ROOT/'TEMPfolder/egg-barrier.32x'
sys.stdout.flush();os._exit(0)
