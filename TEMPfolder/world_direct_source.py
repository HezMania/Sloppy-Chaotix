from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace(' move.l #World_Obj274,(a1)\n move.b d0,obSubtype(a1)',''' move.b d0,obSubtype(a1)
 ; Auto children use native S3K callback pointers directly. Placed parents
 ; keep World_Obj274, so parent-identity checks and source subtypes survive.
 move.l a2,-(sp)
 lea (World_Programs).l,a2
 move.l (a2,d0.w),(a1)
 movea.l (sp)+,a2''');p.write_text(s)
