import os,re,sys
from pathlib import Path
ROOT=Path('.').resolve();sys.path.insert(0,str(ROOT/'tools'));os.environ['ENGINE_TEST_LISTING']=str(ROOT/'TEMPfolder/world-release6.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(ROOT/'TEMPfolder/world-release6-sh2.lst');rom=Path(os.environ.get('BBZ_PROFILE_ROM',ROOT/'TEMPfolder/world-release6.32x')).resolve()
s=(ROOT/'tools/test_32x_bbz_art.py').read_text();s=s.replace("(ROOT/'sonic-engine.32x').read_bytes()",f"Path({str(rom)!r}).read_bytes()").replace("(OUT/'sh2.lst').read_text()","Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()")
s=s.replace('update=core.word(0xfe04)','update=core.word(0xfe04);did_stall=update==last_update')
s=s.replace('if frame%60==0 or held==2:', 'if frame%60==0 or held==2 or did_stall:')
s=s.replace('sum(bool(core.word(0xd000+i*0x4a)', 'sum(bool(core.word(0xd000+i*0x4a)')
s=s.replace("'test-bbz-stress-'", "os.environ.get('BBZ_PROFILE_LABEL','test-bbz-profile6-')").replace("core.save_frame(f'bbz-shield-performance-{region}.png')", 'pass')
s=s.replace('first_present=last_present=presented()', 'first_present=last_present=presented(); profile_initial=dict(animations=[core.byte(0xf7b0+i)for i in range(8)],native_frame=core.word(0xfe04),oscillators=[core.byte(0xfe50+i)for i in range(32)])')
s=s.replace('measured=dict(gameplay_updates=', 'measured=dict(profile_initial=profile_initial,gameplay_updates=')
sys.argv=[str(ROOT/'tools/test_32x_bbz_art.py'),'perf-auto'];exec(compile(s,str(ROOT/'tools/test_32x_bbz_art.py'),'exec'),{'__name__':'__main__','__file__':str(ROOT/'tools/test_32x_bbz_art.py')})
