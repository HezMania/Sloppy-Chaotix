from pathlib import Path
p=Path('tools/test_combi_ntsc.py');s=p.read_text().replace("  if role:\n   core.word", "  if role:\n   before_tag=core.byte(0xd02c)\n   core.word").replace("core.buttons.clear();core.run(3)\n  xs=[]", "core.buttons.clear();core.run(3)\n   assert core.byte(0xd02c)!=before_tag,'Slope leader swap did not occur'\n  xs=[]")
s=s.replace("grounded_curve_frames=curved,x_range=[min(xs),max(xs)]", "grounded_curve_frames=curved,x_range=[min(xs),max(xs)],leader_render_tag=core.byte(0xd02c),verified_role_swap=bool(role)")
p.write_text(s)
