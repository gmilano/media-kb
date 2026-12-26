import sys,os,struct,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import walk154, armc, strict

def find_all(buf,typ):
    return [(off,size,hdr,poff) for off,size,t,hdr,poff,p in armc.iso_walk(buf) if t==typ]

def tfra_entries(buf):
    out=[]
    for off,size,hdr,poff in find_all(buf,b'tfra'):
        ver=buf[poff]; p=poff+4
        p+=4
        flags=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        lens=(((flags>>4)&3)+1,((flags>>2)&3)+1,(flags&3)+1)
        n=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        for i in range(n):
            if ver==1:
                t=struct.unpack('>Q',buf[p:p+8])[0]; p+=8
                mo=struct.unpack('>Q',buf[p:p+8])[0]; p+=8
            else:
                t=struct.unpack('>I',buf[p:p+4])[0]; p+=4
                mo=struct.unpack('>I',buf[p:p+4])[0]; p+=4
            p+=sum(lens)
            out.append(mo)
    return out

def moof_offsets(buf):
    return [off for off,size,t,_,_,p in armc.iso_walk(buf) if t==b'moof' and len(p)==1]

def sidx_anchor(buf):
    res=[]
    for off,size,hdr,poff in find_all(buf,b'sidx'):
        ver=buf[poff]; p=poff+4+4+4
        if ver==0:
            p+=4; first_off=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        else:
            p+=8; first_off=struct.unpack('>Q',buf[p:p+8])[0]; p+=8
        anchor=off+size+first_off
        res.append(dict(sidx_off=off,first_offset=first_off,anchor=anchor,
            anchor_is_moof=(buf[anchor+4:anchor+8]==b'moof' if anchor+8<=len(buf) else False)))
    return res

def mfro_check(buf):
    for off,size,hdr,poff in find_all(buf,b'mfro'):
        sz=struct.unpack('>I',buf[poff+4:poff+8])[0]
        mfra=[(o,s) for o,s,t,_,_,p in armc.iso_walk(buf) if t==b'mfra' and len(p)==1]
        return dict(mfro_size_field=sz, actual_mfra_size=(mfra[0][1] if mfra else None),
                    ok=(bool(mfra) and sz==mfra[0][1]))
    return None

def audit(path,tag):
    buf=open(path,'rb').read()
    tf=tfra_entries(buf); mo=moof_offsets(buf)
    try: dec=strict.decoded_hash(path)
    except Exception as e: dec={'exit':'exc','err':str(e)}
    return dict(tag=tag,size=len(buf),tiling_errors=strict.tiling_errors(buf),
        label_present=armc.iso_read_label(buf) is not None,
        stco_boxes=len(find_all(buf,b'stco')),
        stco_entries=sum(struct.unpack('>I',buf[p+4:p+8])[0] for _,_,_,p in find_all(buf,b'stco')),
        moof=mo, tfra=tf, tfra_matches_moof=(tf==mo),
        tfra_drift=[a-b for a,b in zip(tf,mo)] if len(tf)==len(mo) else None,
        sidx=sidx_anchor(buf), mfro=mfro_check(buf), decoded=dec)
