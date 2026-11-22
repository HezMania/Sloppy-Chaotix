from pathlib import Path
src=Path('../chaotix-master/src/sound/music');dst=Path('sound/s3k/music')
for name,prefix in [('walkin','Walkin'),('hyper_hyper','HyperHyper'),('evening_star','EveningStar'),('moonrise','Moonrise')]:
 (dst/f'World {prefix} Source.asm').write_bytes((src/f'{name}.asm').read_bytes())
