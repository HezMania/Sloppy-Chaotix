from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('@reset:move.b #1,(a1)+\n dbf d0,@reset\n@open:', '@reset:move.b #1,(a1)+\n dbf d0,@reset\n bsr.w World_ResetPaletteMask\n@open:');p.write_text(s)
