"""Execute the actual SH2 transition mask decoder against every packed mask.

Restores one parked reference state per case, injects only a call harness, and
compares all output bytes plus the following512-byte ownership guard.
"""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_egg_barrier as t
ROOT=t.ROOT

def main():
 from signpost_art import decode_common
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 archive=(ROOT/'32x/generated/stage-mask-banks.bin').read_bytes();entries=[(int(a),int(b)*4)for a,b in re.findall(r'dc.l \$02180000\+(\d+),(\d+),',(ROOT/'32x/generated/stage-mask-sources.asm').read_text())]
 t.em.test_rom=lambda:t.ROM.read_bytes();c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);t.press(c,3);c.run(480)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size);original=buf.raw
 def chunks(raw):
  out={};pos=12
  while pos+5<len(raw):
   kind,n=struct.unpack_from('<BI',raw,pos);pos+=5
   if not n:break
   out[kind]=(pos,n);pos+=n
  return out
 locations=chunks(original);sdram,_=locations[36];dest=label('StageMaskSpace');reports=[]
 for index,(offset,length)in enumerate(entries):
  expected=decode_common(archive[offset:],length)
  for height in (1,index+1):
   stem=ROOT/f'TEMPfolder/mask-actual-{index}-{height}'
   stem.with_suffix('.asm').write_text(f''' org $0603F600
 mov.l #${0x02180000+offset:X},r9
 mov.l #${dest:X},r8
 mov.l #{length},r2
 mov r2,r3
 mov #{height},r4
 mov.l #${label('SSZDecodeInto'):X},r0
 jsr @r0
 nop
 mov.l #$2603F200,r1
 mov.l #$13572468,r0
 mov.l r0,@r1
 master_park:
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l #$2000402C,r1
 mov.w @r1,r0
 bra master_park
 nop
 lits
 org $0603F7C0
 slave_park:
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l #$2000402C,r1
 mov.w @r1,r0
 bra slave_park
 nop
 lits
''')
   result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(ROOT))+','+str(stem.with_suffix('.bin').relative_to(ROOT))],capture_output=True)
   assert not result.returncode,result.stdout+result.stderr
   state=bytearray(original)
   for start,payload in((dest-0x06000000,bytes([0xa5])*(22528+512)),(0x3f200,bytes(4)),(0x3f600,stem.with_suffix('.bin').read_bytes())):
    for i,v in enumerate(payload):state[sdram+((start+i)^1)]=v
   for kind,pc in((26,0x0603f600),(29,0x0603f7c0)):
    base,_=locations[kind];struct.pack_into('<I',state,base+16*4,pc);struct.pack_into('<I',state,base+19*4,0xf0)
   c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state))
   for _ in range(6):
    c.run(1);current=t.state_chunks(c);ram=t.swapped(current[36])
    if struct.unpack_from('>I',ram,0x3f200)[0]==0x13572468:break
   else:raise AssertionError(('Decoder did not return',index,height,current[26].hex()))
   actual=bytes(ram[dest-0x06000000:dest-0x06000000+length]);tail=bytes(ram[dest-0x06000000+length:dest-0x06000000+22528+512])
   assert actual==expected,('SH2 mask pixels differ',index,height,len(actual),next((i for i,(a,b)in enumerate(zip(actual,expected))if a!=b),None))
   assert tail==bytes([0xa5])*len(tail),('SH2 mask exceeded owned output',index,height)
   reports.append(dict(index=index,codec=archive[offset],bytes=length,height=height))
 result=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),cases=reports,output_byte_checks=sum(r['bytes']for r in reports),canary_after_every_owned_output=True,scope='Actual SH2 decoder/resource proof; no timing claim.')
 (ROOT/'32x/generated/test-stage-mask-sh2-decoder.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:__import__('traceback').print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
