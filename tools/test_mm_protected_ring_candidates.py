"""Protected-ring broad phases vs31 builder AND the full narrow-phase scan.
MM may defer a protected list withFFFF; every active response must still match.
"""
import hashlib,itertools,json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=0xd4a0;NODES=[0xd940+i*74 for i in range(96)]

def scenario(region='auto'):
 zone=int(os.environ.get('PROTECTED_TEST_ZONE','5'),0);assert zone in(4,5)
 path=t.ROM.resolve();image=path.read_bytes();prior=ROOT/'TEMPfolder/mm-unroll31.32x';prior_image=prior.read_bytes();prior_list=ROOT/'TEMPfolder/mm-unroll31.lst'
 def oldaddr(name):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',prior_list.read_text(),re.M);assert m,name;return int(m[1],16)
 builder_name='BuildCollisionCandidatesAA'if zone==4 else'MM_BuildCollisionCandidates'
 first,last=oldaddr(builder_name),oldaddr('Obj10'if zone==4 else'MM_GetScenery');oldcode=prior_image[first:last];assert len(oldcode)<0xc00
 # The response sentinel adds an instruction before the shape table. Rebind
 # only the old builder's external absolute operands; retain its machine code.
 assert prior_image[oldaddr('React_CollisionSizes'):oldaddr('React_CollisionSizes')+74]==image[t.address('React_CollisionSizes'):t.address('React_CollisionSizes')+74]
 for name in('React_CollisionSizes','Spikes'):
  if oldaddr(name)!=t.address(name):
   offset=-2 if zone==4 and name=='React_CollisionSizes'else 0
   operand=struct.pack('>I',oldaddr(name)+offset);assert operand in oldcode,(name,'Missing old external operand')
   oldcode=oldcode.replace(operand,struct.pack('>I',t.address(name)+offset))
 asm=f''' org $7F000
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d5
 cmp.w ($FFFFA3D2).w,d5
 beq.s wait
 move.w d5,($FFFFA3DE).w
 movea.l ($FFFFA3D4).w,a5
 jsr (a5)
 move.w ($FFFFA3C0).w,($FFFFD034).w
 move.w ($FFFFA3C2).w,($FFFFD4D4).w
 move.w ($FFFFA3C4).w,d0
 add.w d0,($FFFFD010).w
 move.w ($FFFFA3C6).w,d0
 add.w d0,($FFFFD014).w
 move.w ($FFFFA3C8).w,d0
 add.w d0,($FFFFD4B0).w
 move.w ($FFFFA3CA).w,d0
 add.w d0,($FFFFD4B4).w
 tst.w ($FFFFA3CE).w
 beq.s cached
 addi.w #128,($FFFFA200).w
 addi.w #128,($FFFFA204).w
cached:
 lea ($FFFFD000).w,a0
 cmpi.w #1,($FFFFA3CC).w
 beq.s partner
 jsr (${t.address('ReactToItem'):X}).l
 cmpi.w #2,($FFFFA3CC).w
 bne.s done
partner:
 lea ($FFFFD4A0).w,a0
 jsr (${t.address('ReactToItem'):X}).l
done:
 move.w ($FFFFA3DE).w,($FFFFA3D2).w
 bra.w wait
'''
 stem=ROOT/f'TEMPfolder/protected-ring-oracle-zone{zone}-{region}';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(image);payload=stem.with_suffix('.bin').read_bytes();assert len(payload)<0x400 and set(b[0x7f000:0x80000])=={255};b[0x7f000:0x7f000+len(payload)]=payload;b[0x7f400:0x7f400+len(oldcode)]=oldcode;struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);diag=stem.with_suffix('.32x');diag.write_bytes(b);saved=t.ROM;t.ROM=diag;c=t.core(region,1,0,2);t.ROM=saved
 if zone==4:
  c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(P+5)==2
 for a in(P,Q):t.long(c,a,t.address('TTZ_Return'))
 c.byte(0xf744,1);c.run(4);t.long(c,P,0x7f000);c.run(2)
 rng=random.Random(0x37cafe);cases=[]
 # Entries are(col,xoffset,yoffset,visible,spike-special). Objects stay in
 # the exact same ascending slots; farther added rings cannot change order.
 def node(col,x=0,y=0,visible=True,spike=False):return(col,x,y,visible,spike)
 shapes={
  'rings_near':[node(0x47),node(0x47,8)],
  'far_ring_monitor':[node(0x47,-1000),node(0x46)],
  'far_ring_enemy':[node(0x47,-1000),node(0x0b)],
  'far_ring_hazard':[node(0x47,0,1000),node(0x84)],
  'far_ring_special':[node(0x47,1000),node(0xc7)],
  'far_ring_spikes':[node(0x47,-1000),node(0,0,0,True,True)],
  'near_ring_monitor':[node(0x47),node(0x46)],
  'monitor_near_ring':[node(0x46),node(0x47)],
  'far_enemy_near_ring':[node(0x0b,1000),node(0x47)],
  'far_ring_near_ring_monitor':[node(0x47,-1000),node(0x47),node(0x46)],
  'invisible_far_ring_monitor':[node(0x47,-1000,0,False),node(0x46)],
  'padding_ring_monitor':[node(0x47,46),node(0x46,32)],
  'beyond_padding_ring_monitor':[node(0x47,47),node(0x46,32)],
  'outside_monitor_move':[node(0x47,-1000),node(0x46,80)],
 }
 pre_pairs=((120,120),(90,1),(89,120),(120,0),(0,120),(0,0),(65535,65535))
 post_pairs=(None,(0,0),(89,0),(90,0),(0,120),(120,0))
 for mode,pre,post,chosen,name in itertools.product((1,3),pre_pairs,post_pairs,(0,1,2),shapes):
  # Keep a broad orthogonal matrix without multiplying every identical edge.
  if len(cases)%7 and name not in('far_ring_monitor','rings_near'):continue
  cases.append(dict(mode=mode,pre=pre,post=pre if post is None else post,chosen=chosen,name=name,nodes=shapes[name],move=(0,0,0,0),position=(1000,1500),qoffset=(0,0),heights=None))
 # Explicit signed-wrap, exact padding and motion-guard thresholds.
 for mode,chosen,delta,name in itertools.product((1,3),(0,1,2),(-80,-33,-32,32,33,80),('padding_ring_monitor','beyond_padding_ring_monitor','outside_monitor_move','far_ring_spikes')):
  movement=(delta,0,0,0)if chosen==0 else(0,0,delta,0)if chosen==1 else(delta,0,-delta,0)
  cases.append(dict(mode=mode,pre=(120,120),post=(0,0),chosen=chosen,name=name,nodes=shapes[name],move=movement,position=(1000,1500),qoffset=(0,0),heights=None))
 for k in range(256):
  mode=rng.choice((0,1,2,3));pre=rng.choice(pre_pairs);post=rng.choice(post_pairs);chosen=rng.choice((0,1,2))if mode in(1,3)else 0;count=rng.choice((8,32,64,96));entries=[]
  for i in range(count):
   col=rng.choice((0x47,)*6+(0x46,0x0b,0x84,0xc7,0));dx=rng.choice((-1000,-128,-47,-46,-32,-15,-14,0,8,14,15,32,46,47,128,1000));dy=rng.choice((-1000,-128,-64,-32,-16,0,16,32,64,128,1000));entries.append(node(col,dx,dy,rng.randrange(8)!=0,col==0))
  if k%8==0:entries=[node(0x47,(i-48)*100,0)for i in range(96)]
  cases.append(dict(mode=mode,pre=pre,post=pre if post is None else post,chosen=chosen,name='random96'if count==96 else'random',nodes=entries,move=tuple(rng.choice((0,0,-33,-32,32,33))for _ in range(4)),position=rng.choice(((0,0),(65520,65520),(10,65520),(1000,1500))),qoffset=(rng.choice((-256,0,256)),rng.choice((-64,0,64))),heights=rng.choice((None,(38,30),(30,38),(9,7)))))
 for mode in(0,2):
  for chosenpre in((120,120),(120,0)):
   cases.append(dict(mode=mode,pre=chosenpre,post=(0,0),chosen=0,name='partner_absent',nodes=[node(0x47,-1000),node(0x46)],move=(0,0,0,0),position=(1000,1500),qoffset=(0,0),heights=(19,0)))
 onlyring_pressure=0;superset_cases=0;deferred_cases=0;claims=monitors=hurts=0
 def run(method,case):
  for a in range(P,0xf500,74):t.blank(c,a)
  for a in range(0xf560,0xf580):c.byte(a,0)
  for a in range(0xfe12,0xfe5e):c.byte(a,0)
  for a in range(0xf7c8,0xf7e0):c.byte(a,0)
  c.word(0xfe20,8);c.byte(0xfe12,3);c.byte(0xfe10,zone);c.word(0xff84,case['mode']);c.word(0xfe08,0)
  for a in range(0xa000,0xa200):c.byte(a,0xa5)
  heights=case['heights']or((15,19)if case['mode']in(2,3)else(19,15))
  for i,a in enumerate((P,Q)):
   t.long(c,a,t.address('TTZ_Return'));c.byte(a+5,2);c.byte(a+4,4);c.word(a+16,(case['position'][0]+(case['qoffset'][0]if i else 0))&65535);c.word(a+20,(case['position'][1]+(case['qoffset'][1]if i else 0))&65535);c.byte(a+0x1e,heights[i]);c.byte(a+0x1f,9);c.word(a+0x34,case['pre'][i]);c.byte(a+0x20,2 if'monitor'in case['name']else 0);c.byte(a+0x2c,1 if (i==0 and case['mode']in(2,3))or(i==1 and case['mode']==1)else 0)
  for a,(col,x,y,visible,spike)in zip(NODES,case['nodes']):
   t.long(c,a,t.address('Spikes')if spike else t.address('TTZ_Return'));c.byte(a+4,0x84 if visible else 4);c.byte(a+5,2);c.byte(a+0x28,col);c.word(a+16,(case['position'][0]+x)&65535);c.word(a+20,(case['position'][1]+y)&65535);c.byte(a+7,16)
  for i,v in enumerate((*case['post'],*case['move'])):c.word(0xa3c0+i*2,v&65535)
  c.word(0xa3cc,case['chosen']);c.word(0xa3ce,method==2);t.long(c,0xa3d4,0x7f400 if method!=1 else t.address(builder_name));token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token,('Native collision oracle stalled',case['name'],method)
  lists=[]
  for base in(0xa000,0xa100):
   count=c.word(base);assert count<=96 or count==65535
   lists.append(None if count==65535 else[c.word(base+2+i*2)for i in range(count)]);assert all(c.byte(a)==0xa5 for a in range(base+194,base+256)),('Candidate buffer overrun',method,case['name'])
  state=bytes(c.byte(a)for a in range(P,0xf500))+bytes(c.byte(a)for a in range(0xfe12,0xfe5e))+bytes(c.byte(a)for a in range(0xf560,0xf580))+bytes(c.byte(a)for a in range(0xf7c8,0xf7e0))
  return state,lists
 for i,case in enumerate(cases):
  old,oldlists=run(0,case);new,newlists=run(1,case);reference,_=run(2,case)
  assert old==new==reference,('Gameplay differs',i,case['name'],case,[(j,a,b)for j,(a,b)in enumerate(zip(old,new))if a!=b][:12])
  protected=case['pre'][0]>=90 and case['pre'][1]!=0
  deferred=newlists==[None,None]
  if deferred:
   assert zone==5 and protected,('Unprotected/foreign deferred list',i,case)
   deferred_cases+=1
  for before,after in zip(oldlists,newlists):
   if deferred:continue # A sentinel explicitly requests the full legacy scan.
   assert [p for p in after if p in set(before)]==before,('Old list order changed',i,before,after)
   if not protected:assert before==after,('Unprotected geometry changed',i,before,after)
   for a in set(after)-set(before):
    entry=case['nodes'][NODES.index(a)];assert entry[0]==0x47 and entry[3],('Added a nonring/invisible node',i,entry)
  superset_cases+=not deferred and oldlists!=newlists
  if len(case['nodes'])==96 and all(n[0]==0x47 and n[3]for n in case['nodes'])and protected:
   assert deferred or(len(newlists[0])==96 and len(newlists[1])==96);onlyring_pressure+=1
  for a,entry in zip(NODES,case['nodes']):
   off=a-P
   if entry[0]==0x47 and new[off+5]==4:claims+=1
   if entry[0]==0x46 and new[off+5]==4:monitors+=1
  hurts+=new[5]==4 or new[Q-P+5]==4
  if i%250==0:print('Checked protected-ring candidate cases',i,len(cases),flush=True)
 assert superset_cases+deferred_cases>100 and onlyring_pressure>0 and claims>0 and monitors>0 and hurts>0,(superset_cases,deferred_cases,onlyring_pressure,claims,monitors,hurts)
 assert path.read_bytes()==image and prior.read_bytes()==prior_image
 report=dict(zone=zone,region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),baseline_rom_sha256=hashlib.sha256(prior_image).hexdigest(),native_cases=len(cases),true_superset_cases=superset_cases,deferred_legacy_scan_cases=deferred_cases,all96_ring_pressure_cases=onlyring_pressure,claimed_rings=claims,activated_monitors=monitors,hurt_cases=hurts,full_object_and_gameplay_state_equal_to31_and_legacy_scan=True,nondeferred_old_list_order_preserved=True,nondeferred_only_visible_rings_added=True,unprotected_lists_identical=True,buffer_canaries=True,timer_clear_expiry=True,primary_partner_sequential=True,both_character_orders=True,partner_absent=True,coordinate_wrap_and_motion_guard=True)
 (ROOT/f"32x/generated/test-{'aa'if zone==4 else'mm'}-protected-ring-candidates-{region}.json").write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
