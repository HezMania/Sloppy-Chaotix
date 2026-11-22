"""Explicitly resolve Marina's palette controller through original stage dispatch."""
import json,re,struct
from pathlib import Path
from audit_marina_madness import ROOT,REF,ROM,addr,word

def extract():
 text=(REF/'src/main.asm').read_text()
 assert 'move.w\tattraction,d0\n\tadd.w\td0,d0\n\tmove.b\td0,7(a0)' in text
 dispatch=text.split('off_8B1054:',1)[1].split('; -------------------------------------------------------------------------',1)[0]
 labels=re.findall(r'dc.w\s+(\w+)-\*',dispatch)
 assert labels[4]=='loc_8B1302'
 handler=text.split('loc_8B1302:',1)[1].split('loc_8B1316:',1)[0]
 assert 'lea\toff_9B9D22,a2' in handler and '#3,byte_FFC21D' in handler
 records={};variants={}
 for n in range(1,6):
  for t in range(4):
   p=addr('off_9B9D22')+n*8+t*2;p+=struct.unpack_from('>h',ROM,p)[0];key=f'{p+0x700000:08X}';q=p;groups=[]
   while word(q):
    v=p+word(q);q+=2;dest=word(v);v+=2;values=[]
    while word(v)<0xfffe:values.append([word(v),word(v+2)]);v+=4
    groups.append(dict(destination=dest,values=values,ending=word(v)))
   records[key]=groups;variants[n,t]=key
 assert len(records)==1 and [g['destination']for g in next(iter(records.values()))]==[6,58,60,62]
 return records,variants

def main():
 records,variants=extract();p=ROOT/'artunc/MM Scenery/source.json';d=json.loads(p.read_text());old=d['programs']
 if 'transfer_program' not in d:d['transfer_program']=d['stages'][0]['program']
 d['programs'].update(records)
 for s in d['stages']:s['program']=variants[s['level'],s['time']]
 d['palette_dispatch']=dict(stage_allocator='loc_8AAE78',attraction=4,subtype=8,handler='loc_8B1302',table='off_9B9D22',pause_bit=3,normal_deleted_by_room_bit4=False)
 p.write_text(json.dumps(d,separators=(',',':'))+'\n')
 audit=ROOT/'exports/Marina Madness/scenery-audit.json';a=json.loads(audit.read_text());a['palette_programs'].update(records)
 for s in a['variants']:s['palette_program']=variants[s['level'],s['ordinal']]
 a['palette_controller']=d['palette_dispatch'];a['temporary_transfer_controller']=dict(handler='sub_8B14EE',table='off_9B92D2',program=d['transfer_program'],creation='Obj3_0058 state4C / loc_8ACDEA',not_created_by='MM234',delete_bit=4)
 audit.write_text(json.dumps(a,indent=2)+'\n');print('Original MM subtype8 dispatch verified; four native cycles at CRAM3/29/30/31')
if __name__=='__main__':main()
