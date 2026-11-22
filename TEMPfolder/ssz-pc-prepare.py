from pathlib import Path
s=Path('tools/test_ssz_32x.py').read_text().replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')")
s=s.replace('if held>=2:stalls.append(frame)', '''if held>=2:
   stalls.append(frame)
   if held in (2,8,20):
    raw=state.buffer.raw;offset=12;pcs=[]
    while offset+5<state.size:
     kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
     if kind in (26,29):pcs.append(hex(struct.unpack_from('<I',raw,offset+64)[0]))
     offset+=length
    print('STALLPC',frame,held,pcs,flush=True)''')
Path('TEMPfolder/ssz-pc-diagnostic.py').write_text("import sys;sys.path.insert(0,'tools')\n"+s)
