"""Deterministic Kosinski assets for the engine's existing transition decoder."""
from collections import defaultdict,deque
from convert_ghz_chunks import kos_decode

def encode(data):
 data=bytes(data);out=bytearray(2);descriptor=0;bits=0;word=0
 def bit(value):
  nonlocal descriptor,bits,word
  word|=value<<bits;bits+=1
  if bits==16:
   out[descriptor:descriptor+2]=word.to_bytes(2,'little')
   descriptor=len(out);out.extend(b'\0\0');bits=word=0
 positions=defaultdict(deque);i=0
 while i<len(data):
  best=0;offset=0;key=data[i:i+3]
  queue=positions[key]
  while queue and i-queue[0]>8192:queue.popleft()
  for previous in reversed(queue):
   length=0;limit=min(256,len(data)-i)
   while length<limit and data[previous+length]==data[i+length]:length+=1
   if length>best:best=length;offset=previous-i
   if best==limit:break
  if best>=3:
   bit(0);bit(1);encoded=offset&8191
   out.extend((encoded&255,((encoded>>5)&248)|(best-2 if best<=9 else 0)))
   if best>9:out.append(best-1)
   count=best
  else:
   bit(1);out.append(data[i]);count=1
  for j in range(i,i+count):
   k=data[j:j+3];q=positions[k];q.append(j)
   while q and j-q[0]>8192:q.popleft()
  i+=count
 bit(0);bit(1);out.extend(b'\0\0\0')
 out[descriptor:descriptor+2]=word.to_bytes(2,'little')
 assert kos_decode(out)==data,'Kosinski roundtrip'
 return bytes(out)
