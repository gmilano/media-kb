#!/usr/bin/env python3
"""p154 nomination 1: label-then-faststart vs faststart-then-label."""
import sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armc, strict

def run(a):
    p = subprocess.run(a, capture_output=True); return p.returncode, p.stderr.decode('utf-8','replace')

def boxes(path):
    buf=open(path,'rb').read()
    return [t.decode("latin1") for _,_,t,_,_,p in armc.iso_walk(buf) if len(p)==1]

def report(tag, path):
    buf=open(path,'rb').read(); lab=armc.iso_read_label(buf)
    try: h=strict.decoded_hash(path)
    except Exception as e: h={"exit":"exc","err":str(e)}
    return dict(tag=tag, size=len(buf), boxes=boxes(path),
                label_present=lab is not None,
                label_bytes=(len(lab[4]) if lab else 0),
                tiling_errors=strict.tiling_errors(buf), decoded=h)

R={}
BASE="base_tailmoov.mp4"
R['0_base']=report('base, as ffmpeg wrote it (tail-moov)',BASE)
base_h=R['0_base']['decoded']
print("BASE boxes:",R['0_base']['boxes'])
print("BASE decode:",json.dumps(base_h)[:200])

TEXT=armc.annex_e_label(gen_id="globant-studio-001",label="1")
print("label payload bytes:",len(TEXT))

# C3 - label into tail-moov
out,nsz,det=armc.iso_insert_label(open(BASE,'rb').read(),TEXT)
open("c3_labelled.mp4","wb").write(out)
R['1_c3']=report('C3: label into tail-moov',"c3_labelled.mp4")
R['1_c3']['size_fields']=nsz
R['1_c3']['chunk_offsets_patched']=len(det['chunk_offsets_patched'])
print("C3 ancestors touched:",nsz,"chunk offsets patched:",len(det['chunk_offsets_patched']))

# 154-P1 : label THEN +faststart
for prof,args in [("p1_copy_faststart",["-c","copy","-movflags","+faststart"]),
                  ("p1_copy_faststart_map",["-map","0","-c","copy","-movflags","+faststart"]),
                  ("p1_faststart_keepudta",["-c","copy","-movflags","+faststart+use_metadata_tags"]),
                  ("p1_faststart_mapmeta",["-map","0","-c","copy","-map_metadata","0","-movflags","+faststart"])]:
    o=f"{prof}.mp4"
    rc,se=run(["ffmpeg","-nostdin","-y","-i","c3_labelled.mp4"]+args+[o])
    if os.path.exists(o):
        r=report(f"154-P1 profile {prof}",o); r['ffmpeg_exit']=rc
        r['stderr_warns']=any(k in se.lower() for k in ('uuid','discard','drop','ignor'))
        r['stderr_len']=len(se.strip()); r['stderr_tail']=se[-300:]
        R[f'2_{prof}']=r
        print(f"  {prof}: exit={rc} label={r['label_present']} boxes={r['boxes']} warns={r['stderr_warns']}")

# 154-P1c : +faststart FIRST, then label
rc,se=run(["ffmpeg","-nostdin","-y","-i",BASE,"-c","copy","-movflags","+faststart","fs_first.mp4"])
R['3_fs_first']=report('+faststart on unlabelled base',"fs_first.mp4"); R['3_fs_first']['ffmpeg_exit']=rc
print("fs_first boxes:",R['3_fs_first']['boxes'])
out2,nsz2,det2=armc.iso_insert_label(open("fs_first.mp4",'rb').read(),TEXT)
open("p1c_labelled.mp4","wb").write(out2)
r=report('154-P1c: +faststart THEN label',"p1c_labelled.mp4")
r['size_fields']=nsz2; r['chunk_offsets_patched']=len(det2['chunk_offsets_patched'])
R['4_p1c']=r
print("P1c ancestors:",nsz2,"chunk offsets patched:",len(det2['chunk_offsets_patched']),
      "label=",r['label_present'],"decode=",json.dumps(r['decoded'])[:120])

R['_baseline_hash']=base_h
json.dump(R,open("seq_result.json","w"),indent=1,default=str)
