from pathlib import Path
p=Path('TEMPfolder/extend-checkpoint-explosion-test.py');s=p.read_text();s=s.replace("{('-explosion1' if explosion else '')}",'{("-explosion1" if explosion else "")}')
# Escape nested double quotes in the Python replacement string itself.
s=s.replace('"-shield{int(shield)}{("-explosion1" if explosion else "")}.json\'"', '"-shield{int(shield)}{(\\"-explosion1\\" if explosion else \\"\\")}.json\'"')
p.write_text(s)
