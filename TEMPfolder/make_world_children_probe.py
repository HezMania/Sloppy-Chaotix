from pathlib import Path
p=Path('TEMPfolder/profile_world_direct_weather.py');s=p.read_text();a=s.index(' move.l #${address(\'World_Obj274\'):X},(a1)');b=s.index('\ndone:\n',a);s=s[:a]+''' move.b d0,$2C(a1)
 move.l a2,-(sp)
 lea (${address('World_Programs'):X}).l,a2
 move.l (a2,d0.w),(a1)
 movea.l (sp)+,a2
'''+s[b:];s=s.replace('world-direct-weather-probe','world-direct-children-probe');Path('TEMPfolder/profile_world_direct_children.py').write_text(s)
