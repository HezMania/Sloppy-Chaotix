from pathlib import Path
p=Path('TEMPfolder/build_bbz_absolute_column6.py');s=p.read_text();s=s.replace("asm+='BBZ_AbsoluteHeaders: dc.l '+','.join('BBZ_AbsoluteHeader'+i for i,_ in headers)+'\\n'", "asm+='BBZ_AbsoluteHeaders:\\n'\nfor k in range(0,len(headers),4):asm+=' dc.l '+','.join('BBZ_AbsoluteHeader'+i for i,_ in headers[k:k+4])+'\\n'")
p.write_text(s)
