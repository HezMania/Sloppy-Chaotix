"""Read-only source inventory and exact shared collision reuse for Chaotix Techno Tower."""
import collections,json,re,struct,hashlib
from functools import lru_cache
from pathlib import Path
from build_32x_sonic import nemesis
from import_ttz import enigma
from merge_collision import NAMES,to_sonic1_angles
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
SOURCE_ATTRACTION=3 # Source BBZ,SSZ,AA,TTZ,MM order; engine slot6 preserves Legacy Tower0.
ROM=(REF/'out/chaotix.32x').read_bytes()
LISTING=(REF/'out/chaotix.lst').read_text(errors='replace')
@lru_cache(None)
def addr(label):
 m=re.search(r'^([0-9A-F]{8}) +'+re.escape(label)+r':',LISTING,re.M)
 assert m,label
 return int(m[1],16)-0x700000
def word(p):return struct.unpack_from('>H',ROM,p)[0]
def long(p):return struct.unpack_from('>I',ROM,p)[0]
def entry(table,level,time):
 p=addr(table)+SOURCE_ATTRACTION*0x38+level*8+time*2
 return p+struct.unpack_from('>h',ROM,p)[0]
def ptr(p):return (p&0xffffff)-0x700000
def extract(level,time):
 assert entry('StageLayoutIndex',level,time)==addr(f'TechnoTower{level}'+('N' if time==3 else '')+'Layout'),('Wrong source attraction table',level,time)
 p=entry('StageArtIndex',level,time);arts=[bytearray(),bytearray()];side=0
 while True:
  a=long(p);p+=4
  if a==0xffffffff:break
  if a==0:side=1;continue
  arts[side].extend(nemesis(ROM[ptr(a):]))
 p=entry('StageLayoutIndex',level,time);groups=[]
 for pair in range(2):
  data=[]
  while True:
   a=long(p);p+=4;data.extend(v for v, in struct.iter_unpack('>H',enigma(ROM[ptr(a):])))
   if a&0x1000000:break
  groups.append(data)
  if a&0x2000000:groups.append(data.copy());continue
  data=[]
  while True:
   a=long(p);p+=4;data.extend(v for v, in struct.iter_unpack('>H',enigma(ROM[ptr(a):])))
   if a&0x1000000:break
  groups.append(data)
 layouts=[]
 for _ in range(2):layouts.append(enigma(ROM[ptr(long(p)): ]));p+=4
 collision=ROM[ptr(long(entry('StageCollisionIndex',level,time))):][:2048]
 bounds=ptr(long(entry('StageBoundsIndex',level,time)))
 return arts,groups,layouts,collision,struct.unpack_from('>HHBB4H',ROM,bounds)
