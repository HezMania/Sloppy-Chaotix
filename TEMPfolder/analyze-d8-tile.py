from pathlib import Path
import json
s=json.loads(Path('exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34];p=bytes.fromhex(s['pixels']);print('unique rows',len({p[i*32:i*32+32]for i in range(32)}),'unique columns',len({p[i::32]for i in range(32)}));print('zeros',p.count(0),'pixels',len(p))
