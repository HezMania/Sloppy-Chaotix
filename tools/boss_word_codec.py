"""Lossless four-pixel word dictionaries using indexed-row mode7.

Stream starts with big-endian row offsets. The shared dictionary immediately
follows that table, aligned to four bytes. Each row has {7,height:u8} followed by ceil(width/4)
tokens:0..254 select a dictionary word;255 precedes four literal pixel bytes.
The final word is zero-padded, and consumers retain the original source width.
"""
from collections import Counter
import struct


def encode_word_rows(pixels,width,height):
    pixels=bytes(pixels)
    if width<=0 or not 1<=height<=255 or len(pixels)!=width*height:raise ValueError('Invalid source dimensions')
    rows=[[pixels[y*width+x:min(y*width+x+4,(y+1)*width)].ljust(4,b'\0')for x in range(0,width,4)]for y in range(height)]
    dictionary=[word for word,count in Counter(word for row in rows for word in row).most_common(255)]
    lookup={word:i for i,word in enumerate(dictionary)}
    stream=bytearray(height*2);stream.extend(bytes(-len(stream)%4));dictionary_offset=len(stream)
    stream.extend(b''.join(dictionary))
    for y,row in enumerate(rows):
        if len(stream)>65535:raise ValueError('Source row offset exceeds one word')
        struct.pack_into('>H',stream,y*2,len(stream));stream.extend((7,height))
        for word in row:
            index=lookup.get(word)
            if index is None:stream.append(255);stream.extend(word)
            else:stream.append(index)
    return bytes(stream)


def decode_word_row(stream,width,row):
    start=struct.unpack_from('>H',stream,row*2)[0]
    mode,height=stream[start:start+2]
    if mode!=7 or height==0 or row>=height:raise ValueError('Invalid word-row header')
    dictionary=(height*2+3)&~3
    start+=2;output=bytearray()
    while len(output)<width:
        token=stream[start];start+=1
        if token==255:word=stream[start:start+4];start+=4
        else:word=stream[dictionary+token*4:dictionary+token*4+4]
        if len(word)!=4:raise ValueError('Truncated source word')
        output.extend(word)
    return bytes(output[:width])


def decode_word_rows(stream,width,height):
    return b''.join(decode_word_row(stream,width,y)for y in range(height))


if __name__=='__main__':
    import hashlib,json
    from pathlib import Path
    root=Path(__file__).resolve().parents[1]
    source=json.loads((root/'exports/Chaotix Bosses/cttz-sprites.json').read_text())['banks']['55']
    cases=[]
    for number in(0,24,51):
        frame=source[number];pixels=bytes.fromhex(frame['pixels']);width=frame['width'];height=frame['height']
        fragments=[(y,min(20,height-y))for y in range(0,height,20)]if number==51 else[(0,height)]
        for y,h in fragments:
            original=pixels[y*width:(y+h)*width];encoded=encode_word_rows(original,width,h)
            assert decode_word_rows(encoded,width,h)==original,(number,y)
            cases.append(dict(frame=number,source_y=y,width=width,height=h,resident_bytes=len(encoded),source_bytes=len(original),sha256=hashlib.sha256(original).hexdigest()))
    report=dict(passed=True,cases=cases,scope='Original pixel resource roundtrip only; no rendered-pixel, gameplay or timing conclusion')
    (root/'32x/generated/test-boss-word-codec.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
