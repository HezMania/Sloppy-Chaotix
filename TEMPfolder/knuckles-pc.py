exec(open('TEMPfolder/knuckles-inspect.py').read());off=12
while off+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,off);off+=5
 if k in (26,29):print('cpu',k,'pc',hex(struct.unpack_from('<I',raw,off+64)[0]),'regs',raw[off:off+92].hex())
 off+=n
