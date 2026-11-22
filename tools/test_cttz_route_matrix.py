"""Fresh-console actual transport matrix: character selection happens at title."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main(region='auto',alternate=False):
 image=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x')).resolve();sha=hashlib.sha256(image.read_bytes()).hexdigest();reports=[]
 for stage in(range(3,6)if alternate else range(1,6)):
  for mode in(0,1,2,3):
   env=dict(os.environ,CTTZ_TRIP_STAGE=str(stage),CTTZ_TRIP_MODE=str(mode));env.pop('CTTZ_ALT_FERRY',None)
   if alternate:env['CTTZ_ALT_FERRY']='1'
   log=ROOT/f'TEMPfolder/cttz-real-routes-{region}{"-alt"if alternate else""}-s{stage}m{mode}.log'
   with log.open('w')as stream:process=subprocess.run([sys.executable,str(ROOT/'tools/test_cttz_real_routes.py'),region]+(['84']if alternate else []),env=env,stdout=stream,stderr=subprocess.STDOUT)
   output=ROOT/f'32x/generated/test-cttz-real-routes-{region}{"-84-alt"if alternate else""}-s{stage}-m{mode}.json'
   assert process.returncode==0 and output.exists() and 'invalid PC'not in log.read_text(),('Actual source route matrix failed',stage,mode,str(log))
   report=json.loads(output.read_text());assert report['rom_sha256']==sha;reports.extend(report['routes']);print('Checked fresh console routes',region,stage,mode,len(report['routes']),flush=True)
 assert len(reports)==(12 if alternate else 48),len(reports)
 assert hashlib.sha256(image.read_bytes()).hexdigest()==sha
 result=dict(region=region,rom_path=str(image),rom_sha256=sha,fresh_console_per_stage_mode=True,title_character_selection=True,actual_source_routes=len(reports),alternate_button_routes=alternate,routes=reports)
 (ROOT/f'32x/generated/test-cttz-real-route-matrix-{region}{"-alt"if alternate else""}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps({k:v for k,v in result.items()if k!='routes'}),flush=True)
if __name__=='__main__':main(sys.argv[1]if len(sys.argv)>1 else'auto',len(sys.argv)>2 and sys.argv[2]=='alt')
