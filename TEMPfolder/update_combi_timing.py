from pathlib import Path
p=Path('tools/test_combi_ntsc.py');s=p.read_text().replace('core=None','core=None;shlabels=None',1)
s=s.replace("player_frames=0,coherent=0,submitted_both=0,hold_trace=[])","player_frames=0,coherent=0,submitted_both=0,decoded_both=0,hud_active=0,start_hud_fail=core.word(0xf59a),hold_trace=[])")
s=s.replace(' r=active;now,models=meter.sample();', ' global shlabels\n r=active;now,models=meter.sample();')
s=s.replace(" if r['held']>1", ''' r['hud_active']+=int(bool(core.word(0xf586)&16))
 if shlabels is None:
  ls=(ROOT/'32x/generated/sh2.lst').read_text();shlabels={n:int(re.search(r'^([0-9A-F]+)[^\\n]*\\b'+n+':',ls,re.M)[1],16)&0x3ffff for n in('PackedFrame','TailsCommands','Command','DrawTarget')}
 raw=meter.buffer.raw;at=12
 while at+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,at);at+=5
  if k==36:
   d=raw[at:at+n]
   def w(name):p=shlabels[name];return d[p+1]<<8|d[p]
   p=shlabels['DrawTarget'];target=int.from_bytes(bytes((d[p+1],d[p],d[p+3],d[p+2])),'big')
   r['decoded_both']+=int(bool(w('PackedFrame')&127)and bool(w('TailsCommands')&0x200)and(target!=0 or bool(w('Command')&0x200)))
   break
  at+=n
 if r['held']>1''',1)
s=s.replace(" r['passed']=r['gameplay_updates']", " r['hud_submission_failures']=(core.word(0xf59a)-r.pop('start_hud_fail'))&65535\n r['passed']=r['gameplay_updates']")
s=s.replace(" reports.append(r);print", " if r['name']in('catcher-busy-sweep','delivered-pair-busy-hub'):\n  r['passed'] &= r['peak_rings']==32 and r['submitted_both']>=r['video_frames']-2 and r['decoded_both']>=r['video_frames']-2 and r['model_frames']>=100\n r['passed'] &= r['hud_submission_failures']==0\n reports.append(r);print")
p.write_text(s)
