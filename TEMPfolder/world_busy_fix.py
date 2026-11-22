from pathlib import Path
p=Path('tools/test_world_busy.py');s=p.read_text().replace('models=set();positions=set()','models=set();positions=set();committed=False;raw_visible=0');s=s.replace('  submitted+=int(c.word(0xF586)&6==6);positions.add','  raw_visible+=int(c.word(0xF586)&6==6);positions.add');s=s.replace('  safe,visible=coherent_native_source(c,labels,publication);safe_samples+=safe;decoded_visible+=int(visible)if safe else int(c.word(0xF586)&6==6)',r'''  raw=state.buffer.raw;sample=coherent_native_source(raw,c.word(0xF586),publication)
  if sample is not None:committed=sample;safe_samples+=1
  submitted+=committed;at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+length]
    def word(n):p=labels[n];return data[p+1]<<8|data[p]
    p=labels['DrawTarget'];target=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    decoded_visible+=bool(word('PackedFrame')&127)and bool(word('TailsCommands')&0x200)and(target!=0 or bool(word('Command')&0x200))
    break
   at+=length''');s=s.replace('submitted_both_visible=submitted','raw_both_visible=raw_visible,submitted_both_visible=submitted');p.write_text(s)
