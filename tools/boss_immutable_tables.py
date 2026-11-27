"""Deduplicate immutable offset-addressed tables without changing their format."""
import struct

def row_limits(frames, deduplicate=False):
    data=bytearray(len(frames)*4); shared={}
    for i,f in enumerate(frames):
        raw=bytes.fromhex(f['pixels']);w=f['width'];table=bytearray()
        for y in range(f['height']):
            xs=[x for x in range(w) if raw[y*w+x]]
            table.extend(struct.pack('>2H',min(xs) if xs else 0,max(xs)+1 if xs else 0))
        table=bytes(table)
        if not deduplicate or table not in shared:
            at=len(data);data.extend(table);shared[table]=at
        struct.pack_into('>I',data,i*4,shared[table])
    return data

def mono_prefix(raw,w,h,color,deduplicate=False):
    data=bytearray(4+h*2);data[2]=color;shared={}
    for y in range(h):
        row=raw[y*w:(y+1)*w];runs=[];x=0
        while x<w:
            if not row[x]:x+=1;continue
            start=x
            while x<w and row[x]:x+=1
            runs.append((start,x-start))
        table=bytes([len(runs)])+bytes(v for run in runs for v in run)
        if not deduplicate or table not in shared:
            at=len(data);data.extend(table);shared[table]=at
        struct.pack_into('>H',data,4+y*2,shared[table])
    data.extend(bytes((-len(data))%4));struct.pack_into('>H',data,0,len(data))
    return data
