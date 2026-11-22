from pathlib import Path
p=Path('tools/test_cttz_checkpoint_scenery.py');s=p.read_text().replace("base=next((a for a in(0x7fc00,0x7f800,0x7f400)if image[a:a+0x300]==b'\\xff'*0x300),None);assert base is not None", "listing=Path(os.environ.get('ENGINE_TEST_LISTING',ROOT/'sonic32x.lst')).read_text();m=re.search(r'^([0-9A-F]{8})[^\\n]*dcb.b \\$3D3B00-\\*,\\$FF',listing,re.M);assert m; base=(int(m[1],16)+15)&~15;assert base+0x300<=0x3d3b00 and image[base:base+0x300]==b'\\xff'*0x300")
p.write_text(s)
