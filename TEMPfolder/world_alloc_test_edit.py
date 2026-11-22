from pathlib import Path
p=Path('tools/test_world_native_contracts.py');s=p.read_text();at=s.index(' tests={};total=0');s=s[:at]+''' tests={};total=0
 for subtype in(8,12,16,36,64,68,80,92,112):
  for a in range(P+32*74,0xF500,74):blank(a)
  out,sr=invoke('World_SpawnProgram',d0=subtype)
  child=out[9]&65535;assert sr&4 and child==P+32*74
  expected=struct.unpack_from('>I',image,address('World_Programs')+subtype)[0]
  assert ptr(child)==expected and c.byte(child+0x2c)==subtype
  assert out[10]==0x11330000+10*0x10101,('Child allocator clobbered A2',subtype)
 for a in range(P+32*74,0xF500,74):blank(a);long(a,address('TTZ_Return'))
 before=bytes(c.byte(a)for a in range(P+32*74,0xF500));_,sr=invoke('World_SpawnProgram',d0=8)
 assert not sr&4 and before==bytes(c.byte(a)for a in range(P+32*74,0xF500))
 tests['direct_S3K_child_callbacks_source_subtype_and_pool_exhaustion']=10
'''+s[at+len(' tests={};total=0'):];p.write_text(s)
