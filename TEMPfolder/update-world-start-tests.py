from pathlib import Path
for name,var in [('test_32x_sonic.py','core'),('test_32x_objects.py','core'),('test_32x_hud.py','core'),('test_spindash_curves.py','c'),('test_spring2.py','c')]:
 p=Path('tools')/name;s=p.read_text();needle=var+'.run(480)';at=s.index(needle)+len(needle);s=s[:at]+'; __import__("test_level_entry").enter_stage('+var+',0)'+s[at:];
 if name=='test_32x_sonic.py':s=s.replace("ring_map=address('Map_Ring')","ring_map=address('Map_Points')").replace('A ring in an otherwise unused native slot','A native points marker in an otherwise unused slot')
 p.write_text(s)
