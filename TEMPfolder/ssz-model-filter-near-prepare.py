from pathlib import Path
p=Path('TEMPfolder/ssz-model-filter-prepare.py');s=p.read_text().replace('base=0x3dfe00','base=0x7ff00');a=s.index("emit('7000");b=s.index('\nassert all',a)
s=s[:a]+'''emit('700010020440001b0c40001c');branch(0x6200,base+42);emit('223c1800001b0101');branch(0x6700,base+42);emit('0c42001b');branch(0x6600,base+36);emit('4ef9');new.extend(struct.pack('>I',rod));emit('4ef9');new.extend(struct.pack('>I',start+8));emit('4ef9');new.extend(struct.pack('>I',done))''' +s[b:];p.write_text(s)
