from pathlib import Path
p=Path('tools/test_world_scenery.py');s=p.read_text();s=s.replace('oldkind=None;oldzone=None;lightphase=0','oldkind=None;oldzone=None;lightphase=0;previous_raster=None')
s=s.replace('flag=8 if 15<=tick<24 else 0;weather=', 'flag=8 if 15<=tick<24 else 16 if 32<=tick<40 else 48 if 40<=tick<48 else 0;weather=')
s=s.replace("acc=[(a+v*k)&0xffffffff for a,k in zip(acc[:10],factors)]+[(acc[10]-0x4000)&0xffffffff,0]", "frozen=bool(flag&16 and not(flag&32 or complete))\n   if not frozen:acc=[(a+v*k)&0xffffffff for a,k in zip(acc[:10],factors)]+[(acc[10]-0x4000)&0xffffffff,0]")
s=s.replace("assert[c.word(0xcc02+i*4)for i in range(224)]==expected and all(c.word(0xcc00+i*4)==(-x)&65535 for i in range(224)),('Source raster',time,tick)", "expected_raster=previous_raster if frozen else [v for bg in expected for v in ((-x)&65535,bg)]\n   assert[c.word(0xcc00+i*2)for i in range(448)]==expected_raster,('Source raster',time,tick)\n   previous_raster=expected_raster")
s=s.replace('if not flag:', 'if not(flag&8):')
p.write_text(s)
