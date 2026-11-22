from pathlib import Path
p=Path('tools/test_combi_original.py');s=p.read_text().replace('c.run(40)','c.run(40)',1).replace('tap(5,15)','tap(5,100)').replace('range(400)','range(700)').replace("if c.byte(0xfff6):break","if c.byte(0xfff6):break").replace("combi-random-","combi-bay-")
s=s.replace("assert c.word(root+0x30)==1","assert c.word(root+0x30)==1, ('Entry',c.word(root+0x30),c.word(0xf704),c.word(root+20))",1)
s=s.replace("assert tempo()==0x0f", "assert c.word(0xf704)==144\n  assert not any(ptr(a)==address('World_CombiLabel') for a in range(0xd940,0xf500,74))\n  assert tempo()==0x0f",1)
s=s.replace('test-combi-original-','test-combi-bay-');Path('tools/test_combi_bay.py').write_text(s)
