import os,sys,struct,json,functools
os.environ.update(AA_TEST_ROM='TEMPfolder/aa-engine18.32x',ENGINE_TEST_LISTING='TEMPfolder/aa-engine18.lst',ENGINE_TEST_SH2_LISTING='TEMPfolder/aa-engine18-sh2.lst')
sys.path.insert(0,'tools');import test_aa_32x as t
O=t.RenderState
class P(O):
 def __init__(self,c):super().__init__(c);self.c=c;self.n=-1;self.prev=c.word(0xfe04);self.vbl=c.word(0xfe0e)
 def sample(self):
  r=super().sample();self.n+=1;c=self.c;v=c.word(0xfe04);vb=c.word(0xfe0e)
  if self.n<65:
   raw=self.buffer.raw;print('NATIVE',self.n,(v-self.prev)&65535,(vb-self.vbl)&65535,hex(struct.unpack_from('<I',raw,81)[0]),hex(struct.unpack_from('<H',raw,85)[0]),c.byte(0xf62a),c.word(0xf704),hex(c.word(0xff30)),hex(c.word(0xf754)),flush=True)
  self.prev=v;self.vbl=vb;return r
t.RenderState=P
try:print(t.busy('auto',0,3,True,30,0),flush=True)
except BaseException as e:print(e,flush=True)
os._exit(0)
