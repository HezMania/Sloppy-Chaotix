from pathlib import Path
for name in ('tools/build_cttz_scenery.py','tools/test_cttz_scenery.py','tools/test_cttz_source.py'):
 p=Path(name);s=p.read_text().replace("stage['time']<2","stage['time']!=3").replace('stage["time"]<2','stage["time"]!=3').replace('time<2','time!=3').replace('t<2','t!=3');p.write_text(s)
