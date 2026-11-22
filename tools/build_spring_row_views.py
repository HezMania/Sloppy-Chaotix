"""Resident alpha-only row views for the three upright spring player poses."""
import re

def append_spring_row_views(text,who,images):
    """Use reserved frame+12 pointers; nonparticipating descriptors stay zero.

    Each three-byte row is destination-left, signed source delta, count.
    Normal and H-mirrored views are consecutive. A blank row draws the old
    full transparent width, so the shader needs no empty-row branch.
    """
    records=list(re.finditer(r'dc.l '+who+r'Pixels\+(\d+)\s+dc.w (-?\d+),(-?\d+),(\d+),(\d+)\s+dc.l 0',text))
    edits=[];extra='';report={}
    for frame,(w,h,pixels) in sorted(images.items()):
        if not w or not h:continue
        assert w<=64 and h<=64 and len(pixels)==w*h
        rowviews=[[],[]];omitted=0
        for y in range(h):
            ink=[x for x,value in enumerate(pixels[y*w:(y+1)*w])if value]
            left,count=(min(ink),max(ink)-min(ink)+1)if ink else(0,w)
            assert 0<=left<128 and 0<count<=w<128
            right=w-left-count;omitted+=w-count
            rowviews[0].extend((left,left,count))
            rowviews[1].extend((right,(-right)&255,count))
        assert frame<len(records);m=records[frame];assert tuple(map(int,m.groups()[3:]))==(w,h)
        label='SpringTrim'+who+str(frame);edits.append((m.start(),m.end(),m[0][:-1]+label))
        data=rowviews[0]+rowviews[1];extra+='\n'+label+':\n'+''.join('        dc.b '+','.join(map(str,data[i:i+16]))+'\n'for i in range(0,len(data),16))+'        cnop 0,4\n'
        report[frame]=dict(width=w,height=h,opaque_row_view_bytes=len(data),omitted_transparent_pixels=omitted)
    for start,end,value in sorted(edits,reverse=True):text=text[:start]+value+text[end:]
    return text+extra,report
