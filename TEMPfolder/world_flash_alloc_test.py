from pathlib import Path
p=Path('tools/test_world_native_contracts.py');s=p.read_text().replace('for subtype in(8,12,16,36,64,68,80,92,112):','for subtype in(8,12,16,36,64,68,80,92,112,128):').replace("source_subtype_and_pool_exhaustion']=10","source_subtype_and_pool_exhaustion']=11");p.write_text(s)
