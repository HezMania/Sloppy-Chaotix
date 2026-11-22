from pathlib import Path
s=Path('tools/test_island_stream.py').read_text().replace('Island','BBZ').replace('island','bbz').replace('ISLAND_TEST_ROM','BBZ_TEST_ROM')
s=s.replace("path=Path(os.environ['BBZ_TEST_ROM']);", "path=Path(os.environ.get('BBZ_TEST_ROM',os.environ.get('WORLD_TEST_ROM','')));")
start=s.index(";blocks=list(struct.iter_unpack")
end=s.index('\n def long(',start)
s=s[:start]+';rows=None'+s[end:]
start=s.index(' def expected_word(');end=s.index('\n c.run(720)',start)
s=s[:start]+''' def expected_word(layout,side,x,y):
  width=struct.unpack_from('>H',layout,side*2)[0];row=((y&65535)>>7)&31;xx=((x&65535)>>7)&255;chunk=0
  if xx<width or width==4:
   if width==4:xx&=3
   p=struct.unpack_from('>H',layout,8+row*4+side*2)[0]&4095
   if p:chunk=layout[p+xx]
  return struct.unpack_from('>H',rows,chunk*512+((y&127)//8)*32+((x&127)//8)*2)[0]
'''+s[end:]
s=s.replace('0x700+phase','0x200+phase')
s=s.replace("layout=kos_decode((ROOT/f'artunc/BBZ{phase+1}-MD Packed Layout.kos').read_bytes());obj=", "name='BBZ'+(str(phase+1)if phase else'');layout=kos_decode((ROOT/f'artunc/Transition Packed/BBZ/Level_{name}.kos').read_bytes());rows=(ROOT/f'artunc/BBZ Scenery/Tile Rows {phase+1}.bin').read_bytes();obj=")
s=s.replace("address('BBZ_StreamPacked'+direction)","address('BBZ_StreamDictionary'+direction)")
s=s.replace('def scenario(region):', '''def host():
 pairs=(ROOT/'artunc/BBZ Scenery/Shared Row Pairs.bin').read_bytes();asm=(ROOT/'_inc/BBZ Dictionary Archive.asm').read_text();total=0;sha=hashlib.sha256()
 import re
 for n in range(1,6):
  canonical=(ROOT/f'artunc/BBZ Scenery/Tile Rows {n}.bin').read_bytes();rebuilt=bytearray()
  for i in range(len(canonical)//512):
   m=re.search(r'^BBZ_Dict'+str(n)+'_'+str(i)+r':\\n\\s*dc.w ([^\\n]+)',asm,re.M);assert m,(n,i);indices=[int(x)for x in m[1].split(',')];assert len(indices)==8
   for index in indices:rebuilt.extend(pairs[index*64:index*64+64])
  assert rebuilt==canonical,n;sha.update(rebuilt);total+=len(rebuilt)
 assert total==282112,total
 report=dict(status='PASS',decoded_bytes=total,stages=5,canonical_sha256=sha.hexdigest(),dictionary_bytes=len(pairs));(ROOT/'32x/generated/test-bbz-dictionary-host.json').write_text(json.dumps(report,indent=2)+'\\n');print(report)
 return report

def scenario(region):''')
s=s.replace("try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')", "try:\n  host()\n  if len(sys.argv)<2 or sys.argv[1]!='host':scenario(sys.argv[1]if len(sys.argv)>1 else'auto')")
Path('tools/test_bbz_dictionary.py').write_text(s)
