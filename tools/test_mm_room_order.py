"""Independent room replay order proof for every MM checkpoint subset."""
import itertools,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def apply(grid,r):
 x,y=r['source'];w,h=r['size'];dx,dy=r['delta_cells']
 for yy in range(y,y+h):
  for xx in range(x,x+w):grid[yy+dy][xx+dx]=grid[yy][xx];grid[yy][xx]=0
 return grid
def main():
 records=json.loads((ROOT/'exports/Marina Madness/object-metadata.json').read_text())['trips']
 checks=0
 for act,ids in enumerate(((0,),(1,),(2,),(3,4),(5,6,7)),1):
  for bits in range(1<<len(ids)):
   chosen=[i for j,i in enumerate(ids) if bits>>j&1]
   def result(order):
    g=[[y*32+x+1 for x in range(32)] for y in range(32)]
    for i in order:apply(g,records[i])
    return g
   expected=result(chosen)
   for order in itertools.permutations(chosen):assert result(order)==expected,(act,chosen,order);checks+=1
 report={'source':'originalMM8tripcommands','acts':5,'checkpoint_subsets':18,'completion_orders_checked':checks,'all_commute':True}
 (ROOT/'32x/generated/test-mm-room-order.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
