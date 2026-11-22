from pathlib import Path
p=Path('tools/test_cttz_door_busy.py');s=p.read_text().replace('import functools,hashlib,json,os,sys,traceback','import functools,hashlib,json,os,struct,sys,traceback')
s=s.replace(" def put(a,v):c.word(a,v>>16);c.word(a+2,v)",""" def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 def accepted_models(state):
  raw=state.buffer.raw;at=12
  while at+5<state.size:
   kind,n=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    def word(p):return raw[at+p+1]<<8|raw[at+p]
    p=state.labels['ObjectFrameCount'];count=word(p)<<16|word(p+2)
    return[word(state.labels['ObjectFrame']+i*6+4)for i in range(count)]
   at+=n
  raise AssertionError('Missing SDRAM')""")
s=s.replace("queued.update(model-phasebase for model in models if phasebase<=model<phasebase+8)","queued.update((model&255)-phasebase for model in accepted_models(state)if model&0xfc00==0xc400 and phasebase<=model&255<phasebase+8)")
p.write_text(s)
