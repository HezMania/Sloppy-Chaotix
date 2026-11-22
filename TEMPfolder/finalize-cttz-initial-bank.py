from pathlib import Path
p=Path('tools/build_32x_cttz.py');s=p.read_text();old=""" report['runtime']=runtime
 (OUT/'cttz-render-source.json').write_text(json.dumps(report,indent=2)+'\\n')
 print('CTTZ original bank:',report['bank_bytes'],'bytes;',report['colors'],'exact palette groups')
 return report""";new=""" result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',
  '32x/cttz-kernel.asm,32x/generated/cttz-kernel.bin,,32x/generated/cttz-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 listing=(OUT/'cttz-kernel.lst').read_text()
 def entry(name):return int(re.search(r'^([0-9A-F]+)[^\\n]*\\b'+name+':',listing,re.M)[1],16)
 bank=bytearray((OUT/'cttz-object-bank.bin').read_bytes()[:report['bank_bytes']])
 model_offsets=struct.unpack_from('>'+str(report['model_count'])+'I',bank,report['model_table'])
 kernel_offset=len(bank);kernel=(OUT/'cttz-kernel.bin').read_bytes();bank.extend(kernel);bank.extend(bytes((-len(bank))%4))
 gate_offset=len(bank)
 bank.extend(struct.pack('>72I',*(model_offsets[i]for i in runtime['private_gate_indices'])))
 arch_offset=len(bank);arch=contract['source']['banks']['40'][45];pixels=bytes.fromhex(arch['pixels'])
 for tile_y in range(2):
  for tile_x in range(2):
   for y in range(64):
    for x in range(0,128,8):
     bits=0
     for bit in range(8):
      xx=tile_x*128+x+bit;yy=tile_y*64+y
      if xx<arch['width'] and yy<arch['height'] and pixels[yy*arch['width']+xx]:bits|=1<<(7-bit)
     bank.append(bits)
 used=len(bank);assert used<=64576,('CTTZ resident bank exceeds SDRAM ownership',used)
 struct.pack_into('>I',bank,16,runtime['ordinary_count'])
 struct.pack_into('>9I',bank,28,used,kernel_offset+entry('CTTZBankInit'),kernel_offset+entry('CTTZSpecialRecord'),gate_offset,arch_offset,0,kernel_offset+entry('CTTZLZDecode'),model_offsets[contract['names']['CTTZ_Frame_0D8_0']],kernel_offset+entry('CTTZTransparentRestore'))
 (OUT/'cttz-object-bank-packed.bin').write_bytes(bank)
 bank.extend(bytes(64576-used));(OUT/'cttz-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,ordinary_model_count=runtime['ordinary_count'],kernel_offset=kernel_offset,kernel_bytes=len(kernel),arch_mask_offset=arch_offset,arch_mask_tiles=4,gate_table_offset=gate_offset,runtime=runtime,d8_exact_scaler_complete=False)
 (OUT/'cttz-render-source.json').write_text(json.dumps(report,indent=2)+'\\n')
 (OUT/'cttz-bank-layout.asm').write_text(f'CTTZPackedBytes: equ {used}\\nCTTZTailCacheBytes: equ {64576-used}\\n')
 print('CTTZ original bank:',used,'bytes;',report['colors'],'exact palette groups; pose cache',22528+64576-used)
 return report"""
assert old in s;s=s.replace(old,new);p.write_bytes(s.encode('ascii'))
