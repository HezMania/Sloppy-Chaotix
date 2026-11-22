from pathlib import Path
p=Path('TEMPfolder/test_world_original_return.py');s=p.read_text().replace('original-native-scenery-oracle.json','original-native-return-camera-oracle.json');p.write_text(s)
