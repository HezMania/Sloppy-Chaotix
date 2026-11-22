import sys,os,struct
sys.path.insert(0,'tools');import test_mm_32x as t
raw=bytearray(t.ROM.read_bytes());a=t.address('MM_BuildCollisionCandidates');target=t.address('BuildCollisionCandidatesNormal');raw[a:a+6]=struct.pack('>HI',0x4ef9,target)
raw[0x18e:0x190]=struct.pack('>H',sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535)
class R:
 def read_bytes(self):return bytes(raw)
t.ROM=R();t.OUT=t.ROOT/'TEMPfolder/mm-native-profile'
try:r=t.busy('auto',0,1,False,30,2)
except AssertionError as e:r=e.args[0]
print(r);os._exit(0)
