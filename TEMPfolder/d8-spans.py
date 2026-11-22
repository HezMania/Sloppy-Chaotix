from pathlib import Path
import json,collections
p=bytes.fromhex(json.loads(Path('exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34]['pixels']);print(collections.Counter((min(x for x in range(32)if p[y*32+x]),max(x for x in range(32)if p[y*32+x])+1)for y in range(32)))
