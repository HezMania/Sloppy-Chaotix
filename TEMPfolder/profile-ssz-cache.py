import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
source=Path('tools/test_ssz_32x.py').read_text()
source=source.replace("held=held+1 if previous==current else 0;longest=max(longest,held);previous=current", """held=held+1 if previous==current else 0;longest=max(longest,held);previous=current
  if frame<40:
   pcs=[];at=12;raw=state.buffer.raw
   while at+5<len(raw):
    kind,length=struct.unpack_from('<BI',raw,at);at+=5
    if kind in (26,29):
     pcs.append((kind,hex(struct.unpack_from('<I',raw,at+64)[0])))
     if held>=2:print('HOLDREGS',frame,kind,[hex(v)for v in struct.unpack_from('<16I',raw,at)],flush=True)
    if kind==36 and held>=2:
     data=raw[at:at+length];ram=bytearray(length);ram[::2]=data[1::2];ram[1::2]=data[::2]
     print('HOLDWORK',frame,[hex(v)for v in struct.unpack_from('>24I',ram,0x2e8cc)],flush=True)
     target=struct.unpack_from('>I',ram,0x2e8cc)[0]
     print('HOLDKEY',frame,[(hex(k),hex(v),target-v)for k,v in struct.iter_unpack('>2I',ram[0x375a8:0x375a8+31*8])if 0<=target-v<2048],flush=True)
    at+=length
   print('CACHE',frame,current,held,sh2_long(state,'SSZCachedCount'),sh2_long(state,'SSZCachedEnd'),pcs,flush=True)""")
source=source.replace("(ROOT/'sonic32x.lst').read_text()","Path(os.environ['ENGINE_TEST_LISTING']).read_text()")
sys.argv=['tools/test_ssz_32x.py','placed-live-auto','3','1']
exec(compile(source,'tools/test_ssz_32x.py','exec'),{'__name__':'__main__','__file__':str(Path('tools/test_ssz_32x.py').resolve())})
