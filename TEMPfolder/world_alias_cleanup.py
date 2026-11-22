from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();unused=('World_ClawController','World_CordObject','World_PrizeObjects','World_PrizeModes','World_ClawX','World_ClawY','World_ClawVelocity','World_ClawSlot','World_ClawMode','World_ClawPhase','World_ClawTimer');s='\n'.join(l for l in s.splitlines()if not any(l.startswith(x+':')for x in unused))+'\n';p.write_text(s)
