"""Statistical video-boundary PC observations of an unchanged entry timing run."""
import bisect,collections,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_ring_loss as ring
ROOT=Path(__file__).resolve().parents[1]
enc=int(sys.argv[1]);mode=int(sys.argv[2]);frames=int(sys.argv[3]) if len(sys.argv)>3 else 600
names={2:'bbz',3:'ssz',4:'aa',5:'cttz',6:'final',7:'kai'}
shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
def labels(text,base=0):
 return [(base+int(a,16),n)for a,n in re.findall(r'^([0-9A-F]+)\s+(\w+):',text,re.M)]
alllabels=labels(shared)
base=next(a for a,n in alllabels if n=='BGTexture')
symbols=Path(os.environ.get('BOSS_PROFILE_SYMBOLS',ROOT/'32x/generated'))
meta=json.loads((symbols/f'boss-{names[enc]}-render-source.json').read_text())
for k,off in enumerate(meta['kernel_offsets']):
 for a,n in labels((symbols/f'boss-{names[enc]}-kernel-{k}.lst').read_text(),base+off):
  alllabels.append((a,f'K{k}:{n}'))
alllabels.sort();addresses=[a for a,n in alllabels]
native_labels=sorted(labels(Path(os.environ['ENGINE_TEST_LISTING']).read_text()))
native_addresses=[a for a,n in native_labels]
counts={x:collections.Counter()for x in('master','slave','m68k')};pcs={x:collections.Counter()for x in counts};phases=collections.Counter()
hot_registers={x:collections.Counter()for x in counts}
phase_cpu_counts={}
original=ring.RenderState.sample
phase_names=('EggRingPhase','ObjectWorkerStatus','HudWorkerDraw','ObjectFrameCount','SSZCachedCount','SSZCachedEnd')
phase_addrs={n:int(m[1],16)&0x3ffff for n in phase_names if (m:=re.search(r'^([0-9A-F]+)[^\n]*\b'+n+r':',shared,re.M))}
def sample(self):
 result=original(self);raw=self.buffer.raw;off=12;ram=None
 phase=str(getattr(self,'profile_phase','loading'))
 phase_counts_cpu=phase_cpu_counts.setdefault(phase,{x:collections.Counter()for x in counts})
 while off+5<len(raw):
  kind,size=struct.unpack_from('<BI',raw,off);off+=5;chunk=raw[off:off+size];off+=size
  if kind in(26,29):
   cpu='master'if kind==26 else'slave';pc=struct.unpack_from('<I',chunk,64)[0]&0x1fffffff
   at=bisect.bisect_right(addresses,pc)-1
   name=alllabels[at][1]if at>=0 else'unknown'
   counts[cpu][name]+=1;phase_counts_cpu[cpu][name]+=1;pcs[cpu][f'{pc:08X} {name}']+=1
   if any(n in name for n in ('BossScaledTailByte','BossScaledTailSkip','BossScaledLong','BossScaledPartial')):
    regs=struct.unpack_from('<16I',chunk)
    hot_registers[cpu][(name,regs[1]&3,regs[11]&3,regs[2],regs[4],regs[10])]+=1
  elif kind==1:
   pc=struct.unpack_from('<I',chunk,64)[0]&0xffffff
   at=bisect.bisect_right(native_addresses,pc)-1
   name=native_labels[at][1]if at>=0 else'unknown'
   counts['m68k'][name]+=1;phase_counts_cpu['m68k'][name]+=1;pcs['m68k'][f'{pc:06X} {name}']+=1
  elif kind==36:
   ram=bytearray(size);ram[::2]=chunk[1::2];ram[1::2]=chunk[::2]
 if ram is not None:
  phases[tuple((n,struct.unpack_from('>I',ram,a)[0])for n,a in phase_addrs.items())]+=1
 return result
ring.RenderState.sample=sample
try:
 if os.environ.get('BOSS_PROFILE_COMBAT')=='1':
  os.environ['BOSS_TEST_MODE']=str(mode)
  os.environ['BOSS_TEST_TIMING']='1'
  path=ROOT/('tools/test_boss_endgame_combat.py'if enc>=6 else'tools/test_boss_zone_combat.py')
  source=path.read_text();source=source[:source.index("if __name__=='__main__':")]
  scope={'__name__':'profile_fixture','__file__':str(path)}
  exec(compile(source,str(path),'exec'),scope);scope['main'](enc)
 else:
  source=(ROOT/'tools/test_boss_encounter_entry.py').read_text()
  sys.argv=['test_boss_encounter_entry.py',str(enc),str(mode),str(frames)]
  source=source[:source.index("if __name__=='__main__':")]
  scope={'__name__':'profile_fixture','__file__':str(ROOT/'tools/test_boss_encounter_entry.py')}
  exec(compile(source,scope['__file__'],'exec'),scope);scope['scenario'](enc,mode,frames)
except BaseException:traceback.print_exc()
finally:
 report=dict(encounter=enc,mode=mode,frames=frames,ring_bursts=os.environ.get('BOSS_TEST_RING_BURST')=='1',guided_combat=os.environ.get('BOSS_PROFILE_COMBAT')=='1',scope='Statistical PCs sampled once at each video boundary; not a cycle-accurate profiler',nearest_labels={k:dict(v.most_common())for k,v in counts.items()},pcs={k:dict(v.most_common(40))for k,v in pcs.items()},phase_counts=[dict(values=dict(k),samples=v)for k,v in phases.most_common(30)])
 report['phase_cpu_labels']={phase:{cpu:dict(v.most_common(24))for cpu,v in rows.items()}for phase,rows in phase_cpu_counts.items()}
 report['rom_sha256']=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
 report['private_symbols']=str(symbols)
 report['hot_registers']={cpu:[dict(label=k[0],destination_mod4=k[1],source_mod4=k[2],pixels_remaining=k[3],r4=k[4],r10=k[5],samples=v)for k,v in values.most_common(40)]for cpu,values in hot_registers.items()}
 out=ROOT/f'TEMPfolder/boss-pc-profile-{enc}.json';out.write_text(json.dumps(report,indent=2)+'\n');print('PROFILE',out,flush=True)
 sys.stdout.flush();os._exit(0)
