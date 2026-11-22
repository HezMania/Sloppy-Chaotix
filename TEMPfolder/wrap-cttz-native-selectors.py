from pathlib import Path
p=Path('tools/build_32x_cttz.py');s=p.read_text();needle=" report=compiler(**contract,prefix='cttz',symbol='CTTZ',header_bytes=64)\n";new=""" report=compiler(**contract,prefix='cttz',symbol='CTTZ',header_bytes=64)
 selectors=OUT/'cttz-model-selectors.asm';lines=[]
 for line in selectors.read_text().splitlines():
  if 'dc.b' in line and len(line)>220:
   prefix,values=line.split('dc.b',1);items=values.strip().split(',')
   for first in range(0,len(items),16):lines.append((prefix if first==0 else '        ')+'dc.b '+','.join(items[first:first+16]))
  else:lines.append(line)
 selectors.write_text('\\n'.join(lines)+'\\n')
""";assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
