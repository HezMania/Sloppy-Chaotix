from pathlib import Path
p=Path('tools/capture_speed_slider_reference.py');s=p.read_text().replace('[(0xdff2,1)','[(0xdff2,2)').replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')").replace("exports/Speed Slider/chaotix-original.state","exports/Amazing Arena/chaotix-original.state")
out=Path('exports/Amazing Arena');out.mkdir(exist_ok=True)
Path('TEMPfolder/capture-aa-reference.py').write_text("import sys;sys.path.insert(0,'tools')\n"+s)
