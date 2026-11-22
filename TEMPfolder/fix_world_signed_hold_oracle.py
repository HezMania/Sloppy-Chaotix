from pathlib import Path
p=Path('tools/test_world_reference_palettes.py');s=p.read_text().replace('pos,hold,d=clock;hold=(hold-1)&255\n if hold>=128:', 'pos,hold,d=clock;oldhold=hold;hold=(hold-1)&255\n if oldhold==0 or oldhold>=128:');p.write_text(s)
p=Path('tools/test_world_scenery.py');s=p.read_text().replace('pos,hold,d=clocks[i];hold=(hold-1)&255\n     if hold>=128:', 'pos,hold,d=clocks[i];oldhold=hold;hold=(hold-1)&255\n     if oldhold==0 or oldhold>=128:');p.write_text(s)
