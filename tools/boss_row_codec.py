"""Lossless resident rows for wide boss poses, without a full decoded cache.

The descriptor supplies width/height. A big-endian word offset per row points
to {bits:u8, palette_count:u8, palette:u8[count], packed_indices:MSB-first}.
Offsets are relative to the beginning of the stream. Constant rows use zero
bits and one palette entry. Only byte reads are needed after the offset table.
"""
import itertools
import struct


def encode_rows(pixels, width, height, prefer_runs=False, deduplicate=False):
    pixels=bytes(pixels)
    if width<=0 or height<=0 or len(pixels)!=width*height:
        raise ValueError('Invalid source dimensions')
    stream=bytearray(height*2)
    row_offsets={}
    for y in range(height):
        row=pixels[y*width:(y+1)*width]
        if deduplicate and row in row_offsets:
            struct.pack_into('>H',stream,y*2,row_offsets[row])
            continue
        palette=list(dict.fromkeys(row))
        if len(palette)>32:
            raise ValueError(('Row exceeds 32 exact colors',y,len(palette)))
        bits=(len(palette)-1).bit_length()
        if len(stream)>65535:raise ValueError('Row offset exceeds one word')
        indices={value:index for index,value in enumerate(palette)}
        packed=bytearray()
        pending=0;count=0
        for value in row:
            pending=(pending<<bits)|indices[value];count+=bits
            while count>=8:
                count-=8;packed.append((pending>>count)&255)
        if count:packed.append((pending<<(8-count))&255)
        runs=bytearray()
        for value,group in itertools.groupby(row):
            length=sum(1 for _ in group)
            while length:
                part=min(length,255)
                if part<=7:runs.append(((part-1)<<5)|indices[value])
                else:runs.extend((0xe0|indices[value],part))
                length-=part
        if prefer_runs or len(runs)<len(packed):bits=6;packed=runs
        struct.pack_into('>H',stream,y*2,len(stream))
        row_offsets[row]=len(stream)
        stream.extend((bits,len(palette)));stream.extend(palette);stream.extend(packed)
    return bytes(stream)


def decode_rows(stream, width, height):
    """Independent indexed-bit decoder, also usable by the resource oracle."""
    result=bytearray()
    for y in range(height):
        start=struct.unpack_from('>H',stream,y*2)[0]
        bits,count=stream[start:start+2]
        if bits==7:
            from boss_word_codec import decode_word_row
            result.extend(decode_word_row(stream,width,y));continue
        if not 1<=count<=32 or (bits!=6 and bits!=(count-1).bit_length()):
            raise ValueError(('Invalid row header',y,bits,count))
        palette=stream[start+2:start+2+count];start+=2+count
        if bits==6:
            width_done=0
            while width_done<width:
                token=stream[start];start+=1;index=token&31;code=token>>5
                length=code+1
                if code==7:
                    length=stream[start];start+=1
                    if length<8:raise ValueError(('Invalid explicit run',y,length))
                if index>=count or width_done+length>width:raise ValueError(('Invalid source run',y,index,length,width_done))
                result.extend(bytes((palette[index],))*length);width_done+=length
            continue
        for x in range(width):
            bit=x*bits;index=0
            for n in range(bits):
                index=(index<<1)|((stream[start+(bit+n)//8]>>(7-(bit+n)%8))&1)
            if index>=count:raise ValueError(('Invalid row index',y,x,index,count))
            result.append(palette[index])
    return bytes(result)


if __name__=='__main__':
    import hashlib,json
    from pathlib import Path
    root=Path(__file__).resolve().parents[1]
    reference=json.loads((root/'exports/Chaotix Bosses/cttz-sprites.json').read_text())
    cases=[]
    # Original wide body plus every source pose whose rows support this format.
    # This includes transparent rows and all bit widths used by the real art.
    for bank,frames in reference['banks'].items():
        for number,frame in enumerate(frames):
            pixels=bytes.fromhex(frame['pixels']);w,h=frame['width'],frame['height']
            if not w or not h:continue
            if any(len(set(pixels[y*w:(y+1)*w]))>32 for y in range(h)):continue
            packed=encode_rows(pixels,w,h)
            assert decode_rows(packed,w,h)==pixels,(bank,number)
            cases.append(dict(bank=bank,frame=number,width=w,height=h,decoded_bytes=len(pixels),resident_bytes=len(packed),source_sha256=hashlib.sha256(pixels).hexdigest()))
    assert any(v['bank']=='55' and v['frame']==51 for v in cases)
    report=dict(passed=True,cases=cases,scope='Lossless source-row resource check only; no rendered-pixel or timing claim')
    (root/'32x/generated/test-boss-row-codec.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
