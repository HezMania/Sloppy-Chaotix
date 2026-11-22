from pathlib import Path
p=Path('tools/build_32x_cttz.py');s=p.read_text();needle=" used={v for parts,_ in models for b,f,*_ in parts for v in bytes.fromhex(source['banks'][str(b)][f]['pixels'])}";new=""" for name,model_id in names.items():
  for b,f,*_ in models[model_id][0]:
   assert f==255 or f<len(source['banks'][str(b)]),(name,b,f,len(source['banks'][str(b)]))
 used={v for parts,_ in models for b,f,*_ in parts if f!=255 for v in bytes.fromhex(source['banks'][str(b)][f]['pixels'])}""";assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
