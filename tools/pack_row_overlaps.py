"""Share exact row-stripe suffixes without changing runtime pointer reads."""
def pack(raw,record=512,stride=32):
 assert len(raw)%record==0
 chunks=[raw[i:i+record]for i in range(0,len(raw),record)];count=len(chunks)
 parent=list(range(count));incoming={};outgoing={}
 def group(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for overlap in range(record-stride,0,-stride):
  prefixes={}
  for i,c in enumerate(chunks):
   if i not in incoming:prefixes.setdefault(c[:overlap],[]).append(i)
  for i,c in enumerate(chunks):
   if i in outgoing:continue
   for j in prefixes.get(c[-overlap:],()):
    if j in incoming or group(i)==group(j):continue
    outgoing[i]=(j,overlap);incoming[j]=i;parent[group(j)]=group(i);break
 result=bytearray();positions={}
 for i in range(count):
  if i in incoming:continue
  positions[i*record]=len(result);result.extend(chunks[i])
  while i in outgoing:
   j,overlap=outgoing[i];positions[j*record]=len(result)-overlap;result.extend(chunks[j][overlap:]);i=j
 assert len(positions)==count
 assert all(result[p:p+record]==raw[o:o+record]for o,p in positions.items())
 return bytes(result),positions
