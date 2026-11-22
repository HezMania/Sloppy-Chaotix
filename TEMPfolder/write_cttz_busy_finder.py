from pathlib import Path
s=Path('tools/find_mm_busy_sites.py').read_text().replace('MM object','CTTZ object').replace('MM_TEST_ROM','CTTZ_TEST_ROM').replace('import_mm_objects','import_cttz_objects').replace('mm-ground-probe','cttz-ground-probe').replace('Marina Madness','Chaotix Techno Tower').replace('for act in(3,4,5):','for act in(1,2,3,4,5):').replace('0xff8e','0xffd6').replace('0x500+act','0x600+act').replace('range(64,1952,16)','range(64,3984,16)')
s=s.replace("stationary={0x15c:5,0x278:4,0x27c:4,0x1bc:4,0x1b0:3,0x140:2};visible={**stationary,0xe0:1,0x1dc:1}","stationary={0x008:6,0x084:5,0x08c:4,0x090:4,0x0d8:4,0x120:4,0x130:4,0x138:4,0x140:3,0x144:3,0x1cc:4};visible={**stationary,0x0e8:3,0x0ec:3,0x298:3,0x2a8:4,0x2b0:4}")
s=s.replace(";sizes=json.loads((ROOT/'exports/Chaotix Techno Tower/object-metadata.json').read_text())",'')
a=s.index('  # Add exact source hull/gate tops');b=s.index('  candidates.sort',a);s=s[:a]+s[b:]
s=s.replace("candidates.sort(key=lambda r:r['score'],reverse=True);results[str(act)]=candidates[:20];print('ACT',act,json.dumps(candidates[:5]),flush=True)","""candidates.sort(key=lambda r:r['score'],reverse=True)
  wide=[]
  for candidate in candidates:
   if len(wide)>=20:break
   x,y=candidate['x'],candidate['y'];valid=True
   for delta in(-64,-32,32,64):
    c.word(O+16,x+delta);c.word(O+20,y);c.byte(O+5,2);c.byte(0xf5c3,0);long(O,0xffffa300)
    for _ in range(4):
     c.run(1)
     if c.byte(0xf5c3):break
    assert c.byte(0xf5c3)
    distance=(c.word(0xa3f0)+32768)%65536-32768
    if distance or c.byte(0xa3f2):valid=False;break
   if valid:candidate['flat_foreground_half_width']=64;wide.append(candidate)
  results[str(act)]=wide;print('ACT',act,json.dumps(wide[:5]),flush=True)""")
Path('tools/find_cttz_busy_sites.py').write_text(s)
