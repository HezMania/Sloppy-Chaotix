from pathlib import Path
p=Path('tools/test_world_native_contracts.py');s=p.read_text();at=s.index(' assert path.read_bytes()==image');s=s[:at]+''' blank(O);long(O,address('World_ClawPanel'));c.byte(O+0x2c,0x3c);c.word(O+16,1600);c.word(O+20,200);c.word(0xF700,1440);c.word(0xF704,0);c.byte(0x9FA2,0)
 panel=[]
 for tick in range(280):invoke('World_ClawPanel');panel.append(c.word(O+0x38))
 expectedPanel=[]
 for phase in range(16):expectedPanel.extend([phase]*(5 if phase&1 else 2))
 assert panel==[expectedPanel[t%56]for t in range(280)]
 c.byte(0x9FA2,8);before=(c.word(O+0x32),c.word(O+0x38))
 for _ in range(20):invoke('World_ClawPanel')
 assert before==(c.word(O+0x32),c.word(O+0x38))
 tests['independent_source_Down_panel_palette_frames_and_pause']=300
 blank(O);long(O,address('World_Announcement'));c.byte(O+0x2c,0x80);flashes=[]
 for tick in range(1,9):
  invoke('World_Announcement')
  if c.word(0xF590):flashes.append(tick)
 assert flashes==[4] and not ptr(O),('Source flash pulse lifetime',flashes,hex(ptr(O)))
 tests['source_impact_flash_single_visible_tick4_and_delete_tick8']=8
'''+s[at:];p.write_text(s)
