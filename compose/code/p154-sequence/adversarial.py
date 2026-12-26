#!/usr/bin/env python3
"""p154 nomination 2: does pass 153's 2/8 propagator survive sidx/tfra/mfro?"""
import sys,os,struct,json,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import armc, strict

def topo(path):
    buf=open(path,'rb').read()
    return [(t.decode('latin1'),off,size) for off,size,t,_,_,p in armc.iso_walk(buf) if len(p)==1]

def find_all(buf,typ):
    return [(off,size,hdr,poff) for off,size,t,hdr,poff,p in armc.iso_walk(buf) if t==typ]

def tfra_entries(buf):
    """Absolute moof offsets recorded in tfra."""
    out=[]
    for off,size,hdr,poff in find_all(buf,b'tfra'):
        ver=buf[poff]; p=poff+4
        track=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        flags=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        lens=((flags>>4)&3)+1,((flags>>2)&3)+1,(flags&3)+1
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

def sidx_anchor_ok(buf):
    """sidx first_offset is relative to the END of the sidx box; check target is a moof."""
    res=[]
    for off,size,hdr,poff in find_all(buf,b'sidx'):
        ver=buf[poff]; p=poff+4
        p+=4                     # reference_ID
        p+=4                     # timescale
        if ver==0: p+=4; first_off=struct.unpack('>I',buf[p:p+4])[0]; p+=4
        else: p+=8; first_off=struct.unpack('>Q',buf[p:p+8])[0]; p+=8
        anchor=off+size+first_off
        res.append(dict(sidx_off=off,first_offset=first_off,anchor=anchor,
                        anchor_is_moof=buf[anchor+4:anchor+8]==b'moof' if anchor+8<=len(buf) else False))
    return res

def mfro_ok(buf):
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
    return dict(tag=tag,size=len(buf),
        tiling_errors=strict.tiling_errors(buf),
        label_present=armc.iso_read_label(buf) is not None,
        stco_boxes=len(find_all(buf,b'stco')),
        stco_entries=sum(struct.unpack('>I',buf[p+4:p+8])[0] for _,_,_,p in find_all(buf,b'stco')),
        moof_offsets=mo, tfra_entries=tf,
        tfra_matches_moof=(tf==mo),
        sidx=sidx_anchor_ok(buf), mfro=mfro_ok(buf), decoded=dec)

R={}
SRC="frag4.mp4"
print("TOP-LEVEL LAYOUT of",SRC)
for t,o,s in topo(SRC): print(f"   {t} off={o} size={s}")
R['before']=audit(SRC,'frag4.mp4 as mp4fragment wrote it')
print("\nBEFORE: tfra==moof?",R['before']['tfra_matches_moof'],
      "stco boxes:",R['before']['stco_boxes'],"stco entries:",R['before']['stco_entries'])
print("        sidx:",R['before']['sidx'],"\n        mfro:",R['before']['mfro'])

TEXT=armc.annex_e_label(gen_id="globant-studio-001",label="1")
out,nsz,det=armc.iso_insert_label(open(SRC,'rb').read(),TEXT)
open("frag4_labelled.mp4","wb").write(out)
R['after']=audit("frag4_labelled.mp4",'after pass 153 2/8 propagator')
R['after']['ancestors_touched']=nsz
R['after']['chunk_offsets_patched']=len(det['chunk_offsets_patched'])
print("\nAFTER 153 propagator: ancestors touched",nsz,"chunk offsets patched",
      len(det['chunk_offsets_patched']))
print("   label:",R['after']['label_present'],"tiling errors:",len(R['after']['tiling_errors']))
print("   tfra==moof?",R['after']['tfra_matches_moof'])
print("   tfra says:",R['after']['tfra_entries'],"real moof:",R['after']['moof_offsets'])
print("   sidx:",R['after']['sidx'])
print("   mfro:",R['after']['mfro'])
print("   decode:",json.dumps(R['after']['decoded'])[:200])
print("   BEFORE decode:",json.dumps(R['before']['decoded'])[:200])
json.dump(R,open("adversarial_result.json","w"),indent=1,default=str)
