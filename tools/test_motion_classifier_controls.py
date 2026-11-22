"""Prove motion classification rejects missing, desynchronized and held poses."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)>1 and sys.argv[1]=='worker':
 region,control=sys.argv[2:4];source=(ROOT/'tools/test_32x_sonic.py').read_text()
 injection={'hidden':'    core.byte(tails+0x22,0)\n','lag':'    core.word(0xf5c0+24,0x4e71)\n    core.word(0xf5c0+26,0x4e71)\n','hold':'    core.word(0xf5c0+6,0)\n'}[control]
 source=source.replace('    core.word(sonic,0xff)\n',injection+'    core.word(sonic,0xff)\n',1)
 scope={'__name__':'motion_negative_control','__file__':str(ROOT/'tools/test_32x_sonic.py')};exec(compile(source,scope['__file__'],'exec'),scope)
 em=scope['emulator'];rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 from png_indexed import read
 colors=read(ROOT/'artunc/Players/Sonic32X.png')[3];palette=[((r*31//255)<<11)|(((g*31//255)*2+1)<<5)|(b*31//255)for r,g,b in colors]
 expected={'hidden':'Tails trails or missing pixels','lag':'Player sprites and native marker presented different frames','hold':'Motion fixture repeated a displayed frame'}[control]
 try:scope['verify_motion_sync'](c,scope['address']('DisplaySprite'),palette[1:])
 except AssertionError as error:
  assert expected in str(error),(control,str(error));print('EXPECTED_FAILURE',control,str(error),flush=True);os._exit(0)
 raise AssertionError('Invalid motion fixture was incorrectly accepted: '+control)
else:
 cases=[]
 for region in('auto','pal'):
  for control in('hidden','lag','hold'):
   p=subprocess.run([sys.executable,__file__,'worker',region,control],cwd=ROOT,capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
   proof=next(line for line in p.stdout.splitlines()if line.startswith('EXPECTED_FAILURE'));cases.append(dict(region=region,control=control,evidence=proof));print(proof,flush=True)
 result=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=cases,unchanged_phase_and_alternation_assertions=True,source_support_presence_threshold=True)
 (ROOT/'32x/generated/test-motion-classifier-controls.json').write_text(json.dumps(result,indent=2)+'\n')
