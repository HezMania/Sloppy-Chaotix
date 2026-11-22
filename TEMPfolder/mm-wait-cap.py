import os,sys,struct,json
sys.path.insert(0,'tools');import test_mm_32x as t
base=t.ROM.read_bytes();at=t.address('Mars_WaitQueued');needle=bytes.fromhex('0c3900dc00c00008');q=base.index(needle,at,at+80)
for cap in (0xc0,0xd0,0xe0):
 raw=bytearray(base);raw[q+3]=cap;raw[0x18e:0x190]=struct.pack('>H',sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535)
 class R:
  def read_bytes(self):return bytes(raw)
 t.ROM=R();t.OUT=t.ROOT/'TEMPfolder/mm-native-profile'
 try:r=t.busy('auto',0,1,False,30,2)
 except AssertionError as e:r=e.args[0] if e.args else {}
 print(cap,{k:r.get(k) for k in ('gameplay_updates','presented_frames','longest_renderer_hold','stalls')},flush=True)
os._exit(0)
