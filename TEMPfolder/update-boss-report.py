from pathlib import Path
p=Path('tools/import_chaotix_bosses.py');s=p.read_text().replace("source_blocks=[dict(start=a,end_exclusive=b)for a,b in BLOCKS],source_labels=", "source_blocks=[dict(start=a,end_exclusive=b)for a,b in BLOCKS],kai_source_blocks=[dict(start=a,end_exclusive=b)for a,b in KAI_BLOCKS],kai_entry='Standalone original main fight after the retail introduction',source_labels=")
p.write_text(s)
