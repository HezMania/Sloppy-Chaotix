"""Verify warning reuse is disabled independently when edited label alpha differs."""
import copy,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build_32x_hud as hud
ROOT=Path(__file__).resolve().parents[1]
def main():
 original=hud.png_pixels;w,h,sheet=original(ROOT/'artunc/HUD 32X.png',alpha=True);results=[]
 for name,edits,expected in [('original',(),0x60),('time-alpha',((64,24,True),),0x20),('rings-alpha',((64,40,True),),0x40),('both-alpha',((64,24,True),(64,40,True)),0),('rgb-only',((64,24,False),),0x60)]:
  pixels=copy.deepcopy(sheet)
  for x,y,alpha in edits:
   # Pick existing opaque ink for RGB edits, so only alpha tests change silhouettes.
   if not alpha:
    x,y=next((xx,yy)for yy in range(y,y+16)for xx in range(x,x+40)if pixels[yy][xx][3])
   r,g,b,a=pixels[y][x];pixels[y][x]=(r,g,b,255-a)if alpha else(0,0,0,a)
  hud.png_pixels=lambda *a,**kw:(w,h,pixels)
  out=ROOT/'TEMPfolder/hud-alpha-guard'/name;out.mkdir(parents=True,exist_ok=True);hud.build_hud(ROOT,out)
  report=json.loads((out/'hud-reuse-report.json').read_text());assert report['warning_reuse_mask']==expected,(name,report)
  results.append(dict(case=name,mask=expected))
 hud.png_pixels=original
 (ROOT/'32x/generated/test-hud-alpha-guard.json').write_text(json.dumps(results,indent=2)+'\n');print('PASS',results)
if __name__=='__main__':main()
