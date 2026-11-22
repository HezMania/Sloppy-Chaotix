from pathlib import Path
p=Path('_inc/Island Scenery.asm');s=p.read_text().replace(' move.w (v_screenposx).w,88(a3)\n beq.s @vertical',' move.w (v_screenposx).w,88(a3)\n tst.w d0\n beq.s @vertical');p.write_text(s)
p=Path('tools/build_island_stage_config.py');s=p.read_text().replace("meta=json.loads((ROOT/'levels/island-import.json').read_text());", "assert json.loads((ROOT/'artunc/Island Scenery/source.json').read_text())['animation']is None,'Add mutable tile identities before enabling native tile animations'\n meta=json.loads((ROOT/'levels/island-import.json').read_text());");p.write_text(s)
p=Path('tools/import_island.py');s=p.read_text().replace('new_collision_profiles=added,','new_collision_profiles=[dict(source=i,destination=remap[i])for i in(77,78,88)],');p.write_text(s)
