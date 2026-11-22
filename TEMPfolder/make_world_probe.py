from pathlib import Path
p=Path('TEMPfolder/world_entry_probe.py');s=p.read_text().replace('world-release1','world-release2');i=s.index("print('Objects'");s=s[:i]+'''c.word(0xD010,2700);c.word(0xD014,168);c.word(0xD4B0,2690);c.word(0xD4B4,168);c.word(0xF700,2540)
for n in range(500):
 c.run(1)
 if n%40==0:
  active=[a for a in range(0xD940,0xF500,74)if (c.word(a)<<16|c.word(a+2))==address('World_Obj274')and c.byte(a+0x2c)==0x14]
  print(n,'roulette',[(hex(a),c.word(a+0x30),c.word(a+0x3a),c.word(a+20))for a in active],'cam',c.word(0xF700),c.word(0xF704),'actors',c.word(0xD010),c.word(0xD014),c.word(0xD4B0),c.word(0xD4B4),'locks',hex(c.word(0xF568)),hex(c.word(0xF56A)),flush=True)
print('Done',flush=True)
os._exit(0)
''';Path('TEMPfolder/world_roulette_probe.py').write_text(s)
