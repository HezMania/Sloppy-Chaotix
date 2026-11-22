from pathlib import Path
p=Path('tools/verify_combi_replacement.py');s=p.read_text().replace("assert rom[0xa0000:0xdf000]==old[0xa0000:0xdf000], 'SH2 program changed'", "sh2=(g/'sh2.bin').read_bytes();assert rom[0xa0000:0xa0000+len(sh2)]==sh2\nassert 'PlayerBankRefresh'in(g/'sh2.lst').read_text()")
s=s.replace('unchanged_sh2=True','transition_palette_refresh=True');p.write_text(s)
p=Path('tools/test_combi_replacement.py');s=p.read_text();s=s.replace(' orders=[]', '''
 original_tags=(c.byte(0xd02c),c.byte(0xd4cc))
 original_partner=ptr(0xd4a0)
 orders=[]''',1)
s=s.replace("assert c.word(root+0x30)==0 and c.word(0x9fa0)==0", "assert c.word(root+0x30)==0 and c.word(0x9fa0)==0\n  assert (c.byte(0xd02c),c.byte(0xd4cc))==original_tags and ptr(0xd4a0)==original_partner,'Cancellation changed the existing pair'",1)
s=s.replace("real_partner_delivered=True,", "real_partner_delivered=True,cancellation_preserves_existing_pair=True,")
p.write_text(s)
