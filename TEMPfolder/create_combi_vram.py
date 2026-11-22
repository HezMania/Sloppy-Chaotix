from pathlib import Path
s=Path('tools/test_combi_seamless.py').read_text();at=s.index(' gold=[];states=');s=s[:at]+'''
 def vram():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if k==3:
    d=raw[at:at+n];out=bytearray(n);out[::2]=d[1::2];out[1::2]=d[::2];return bytes(out)
   at+=n
  raise AssertionError('VRAM missing')
 before_vram=None
'''+s[at:];s=s.replace('  if state==8:\n   gold.append', "  if state==8:\n   before_vram=vram()\n   gold.append",1)
s=s.replace("   gold.append(max(claw_gold(lastx,lasty),claw_gold()));assert", "   after=vram();changes=[i for i,(a,b)in enumerate(zip(before_vram,after))if a!=b];print('VRAM changed',len(changes),'pattern',sum(i<0xc000 for i in changes),[hex(i)for i in changes[:16]],flush=True)\n   (ROOT/'TEMPfolder/combi-pre.vram').write_bytes(before_vram);(ROOT/'TEMPfolder/combi-post.vram').write_bytes(after)\n   gold.append(max(claw_gold(lastx,lasty),claw_gold()));assert",1)
Path('TEMPfolder/probe_combi_vram.py').write_text(s)
