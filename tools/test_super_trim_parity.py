"""Pixel parity of the optimized span clip against the unchanged full-span path."""
import sys,os,struct,json,traceback
import test_super_sonic as t

def snapshot(c):
 c.dll.retro_serialize_size.restype=t.C.c_size_t;n=c.dll.retro_serialize_size();b=t.C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);return bytearray(b.raw)
def restore(c,b):
 data=t.C.create_string_buffer(bytes(b));assert c.dll.retro_unserialize(data,len(b))
def disable(b,offset):
 b=bytearray(b);at=12
 while at+5<len(b):
  k,n=struct.unpack_from('<BI',b,at);at+=5
  if k==36:
   b[at+offset:at+offset+4]=bytes.fromhex('0b000900')
   branch=t.labels['SuperInsideBranch'];b[at+branch:at+branch+2]=bytes.fromhex('0900')
   return b
  at+=n
 raise AssertionError('No SDRAM')
def main(choice=1,stage=0x200):
 c=t.boot(0,choice,stage,2);t.transform(c,999);channel=c.byte(0xf7f4)-1
 for a in range(0xd940,0xf500,74):t.put(c,a,0)
 t.put(c,0xd000,t.address('DisplaySprite'));t.put(c,0xd4a0,0);t.put(c,0xd4ea,0);c.byte(0xf744,1);c.byte(0xd02d,0);c.word(0xd00a,0x8000);c.run(4)
 if stage==0x501:c.word(0xf700,1850);c.word(0xf704,1742);c.word(0xf646,1838)
 cases=[]
 for original in(0x75,0xb5,0xbd):
  for angle in range(16,256,16):
   for facing in(0,1):
    c.word(0xd010,c.word(0xf700)+(12 if angle==16 else 160));c.word(0xd014,c.word(0xf704)+(88 if stage==0x501 else 100));c.byte(0xd022,t.report['frame_ids'][str(original)]);c.byte(0xd026,angle);c.byte(0xd02a,facing);c.byte(0xd004,4|facing);c.byte(0xd020,0)
    initial=snapshot(c)
    def advance():
     for _ in range(8):
      c.byte(0xd022,t.report['frame_ids'][str(original)]);c.byte(0xd026,angle);c.byte(0xd02a,facing);c.byte(0xd004,4|facing);c.word(0xfe04,100);c.run(1)
    restore(c,initial);advance();optimized=t.pixels(c);end=snapshot(c)
    reference=disable(initial,t.labels['TailsPixels'if channel else'SonicPixels']+23488);restore(c,reference);advance();baseline=t.pixels(c)
    # The water surface animates independently of the actor shader. Compare
    # the complete actor footprint (including transparent margins) underwater;
    # dry scenes additionally require whole-frame parity.
    cx=12 if angle==16 else 160;cy=88 if stage==0x501 else 100
    points=((x,y)for y in range(max(0,cy-40),min(224,cy+40))for x in range(max(0,cx-40),min(320,cx+40)))if stage==0x501 else((x,y)for y in range(224)for x in range(320))
    bad=[(x,y,optimized[y][x],baseline[y][x])for x,y in points if optimized[y][x]!=baseline[y][x]]
    assert not bad,('Rotated source parity',choice,stage,original,angle,facing,bad[:16])
    cases.append((original,angle,facing));restore(c,end)
 result=dict(rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),passed=True,choice=choice,stage=stage,frames=len(cases),compared_pixels=sum((52 if a==16 else 80)*80 for _,a,_ in cases)if stage==0x501 else len(cases)*320*224,cases=cases);(t.OUT/f'super-trim-parity-{choice}-{stage}.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items()if k!='cases'}),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]))
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
