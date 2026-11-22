from pathlib import Path
p=Path('32x/object-buckets.asm');s=p.read_text();needle='''        cmp/eq r3,r2
        bt ObjectBucketMesh
ObjectBucketRope:''';new='''        cmp/eq r3,r2
        bt ObjectBucketMesh
        mov #6,r3
        cmp/eq r3,r2
        bt ObjectBucketMesh
ObjectBucketRope:''';assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
