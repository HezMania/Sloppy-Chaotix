from pathlib import Path
import json,hashlib
r=Path.cwd();out=r/'32x/generated';target='489debf096d05f6d63f3f82e472423fd57a53775a80685b4c71a05c16db33358'
def restore(log,name):
 d=json.loads(next(x[7:]for x in log.read_text().splitlines()if x.startswith('REPORT ')));assert d['rom_sha256']==target;(out/name).write_text(json.dumps(d,indent=2)+'\n')
for region in('auto','pal'):
 for mode in(1,3):
  for shield,fx in((0,0),(1,0),(1,1)):
   log=r/'TEMPfolder'/(f'checkpoint76-explosion-{region}-{mode}.log'if fx else f'checkpoint76-busy-{region}-{mode}-{shield}.log')
   name=f'test-checkpoint-busy-{region}-mode{mode}-act2-time0-shield{shield}'+('-explosion1'if fx else'')+'.json';restore(log,name)
 restore(r/f'TEMPfolder/checkpoint76-source-{region}.log',f'test-checkpoint-render-{region}.json')
 restore(r/f'TEMPfolder/checkpoint76-clipped-{region}.log',f'test-resident-clipped-{region}.json')
print('RESTORED76 reports')
# Find just the recent prototypecartridge without touching any outputs.
want='3ec0754922aaefaec9cd33e566bf7064a9dda08e71ee1898ca0b83156b8b7235'
for p in sorted((r/'TEMPfolder').rglob('*.32x'),key=lambda p:p.stat().st_mtime,reverse=True)[:80]:
 if hashlib.sha256(p.read_bytes()).hexdigest()==want:print('PROTOTYPEMATCH',p);break
