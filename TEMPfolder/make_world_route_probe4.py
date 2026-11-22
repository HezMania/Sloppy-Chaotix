from pathlib import Path
s=Path('TEMPfolder/world_roulette_probe.py').read_text().replace('world-release2','world-release4');s=s.replace('range(500)','range(1100)');s=s.replace(' c.run(1)\n if n%40==0:', ''' active=[a for a in range(0xD940,0xF500,74)if(c.word(a)<<16|c.word(a+2))==address('World_Obj274')and c.byte(a+0x2c)==0x14]
 if active and c.word(active[0]+0x30)==7:
  c.buttons.add(7)
  if c.word(0xD010)>2900:c.buttons.add(8)
 else:c.buttons.clear()
 c.run(1)
 if n%40==0:''');Path('TEMPfolder/world_roulette_probe4.py').write_text(s)
