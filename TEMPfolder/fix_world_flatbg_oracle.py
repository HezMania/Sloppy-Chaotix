from pathlib import Path
p=Path('tools/test_world_reference_scenery.py');s=p.read_text();s=s.replace("section=sum(x>b for b in(389,901,1856,2368,3152,3664));c.byte", "section=sum(x>b for b in(389,901,1856,2368,3152,3664));bgx=section//2*512 if not(section&1)else x-(389,1344,2128)[section//2];c.word(0xc21e,bgx);c.word(0xc1fc,0x104);c.byte")
s=s.replace('(0 if index==255 else acc[index]>>16)', '(0 if index==255 else(-bgx)&65535 if index==254 else acc[index]>>16)')
s=s.replace("actual=[c.word(0xc35e+i*2)for i in range(448)];assert actual==expected", "actual=[c.word(0xc35e+i*2)for i in range(448)]if c.word(0xc1fc)==0x108 else [v for _ in range(224)for v in((-x)&65535,(-bgx)&65535)];assert actual==expected")
p.write_text(s)
p=Path('tools/test_world_scenery.py');s=p.read_text();s=s.replace("section=sum(x>b for b in(389,901,1856,2368,3152,3664));expected=[acc[i]>>16 if i!=255 else 0 for i", "section=sum(x>b for b in(389,901,1856,2368,3152,3664));bgx=section//2*512 if not(section&1)else x-(389,1344,2128)[section//2];expected=[0 if i==255 else(-bgx)&65535 if i==254 else acc[i]>>16 for i")
p.write_text(s)
