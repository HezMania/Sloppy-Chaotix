from pathlib import Path
p=Path('tools/test_cttz_scenery.py');s=p.read_text().replace("  assert c.byte(0xff9f)==1", "  assert not any(c.byte(0x9ff2+i)for i in range(14)),('Foreign MM candidate cache corrupted CTTZ workspace',level,time,[c.byte(0x9ff2+i)for i in range(14)])\n  assert c.byte(0xff9f)==1");p.write_text(s)
