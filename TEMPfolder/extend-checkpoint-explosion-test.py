from pathlib import Path
p=Path('tools/test_checkpoint_32x.py');s=p.read_text();s=s.replace('def busy(region,mode=1,act=1,time=0,shield=False):','def busy(region,mode=1,act=1,time=0,shield=False,explosion=False):').replace('shield_packets=0)','shield_packets=0,explosion_added=False,explosion_models=set())')
s=s.replace("meta['shield_packets']+=any(tag&0xc000==0x4000 and 136<=tag&255<=141 for tag in tags);break","meta['shield_packets']+=any(tag&0xc000==0x4000 and 136<=tag&255<=141 for tag in tags)\n     meta['explosion_models'].update(tag&255 for tag in tags if tag&0xc000==0 and 142<=tag&255<=149);break")
a="""       t.blank(c,p);t.long(c,p,t.address('ShieldItem'));c.byte(0xfe2c,1);break
   value=run(n)"""
b="""       t.blank(c,p);t.long(c,p,t.address('ShieldItem'));c.byte(0xfe2c,1);break
    if explosion:
     for p in range(0xd940,0xf500,74):
      if not(c.word(p)or c.word(p+2)):
       # A destroyed monitor starts ExplosionItem at routine2, with no animal.
       # Let its normal callback run every pose and delete itself naturally.
       t.blank(c,p);t.long(c,p,t.address('ExplosionItem'));c.byte(p+5,2);c.word(p+16,c.word(0xf700)+192);c.word(p+20,c.word(0xf704)+112);meta['explosion_added']=True;break
   value=run(n)"""
assert a in s;s=s.replace(a,b)
s=s.replace('shield=shield)\n (OUT/',"shield=shield,explosion=explosion,explosion_added=meta['explosion_added'],explosion_models=sorted(meta['explosion_models']))\n (OUT/")
s=s.replace("-shield{int(shield)}.json'","-shield{int(shield)}{(\"-explosion1\" if explosion else \"\")}.json'")
s=s.replace(" if shield:assert meta['shield_packets']>=598,result"," if shield:assert meta['shield_packets']>=598,result\n if explosion:assert meta['explosion_added'] and meta['explosion_models']==set(range(142,150)),result")
s=s.replace("bool(int(sys.argv[5]))if len(sys.argv)>5 else False)","bool(int(sys.argv[5]))if len(sys.argv)>5 else False,bool(int(sys.argv[6]))if len(sys.argv)>6 else False)")
compile(s,str(p),'exec');p.write_bytes(s.encode('utf-8'))
