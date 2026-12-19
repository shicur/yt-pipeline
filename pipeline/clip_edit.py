"""Clip-Renderer v3: Cold Open, Schnitte auf den Beat, Punch-Zoom + Lichtblitz an jedem Schnitt, Zweistufen-Text, End-Karte."""
import subprocess, os, json, sys
F = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-SemiBold.ttf"
FB = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-ExtraBold.ttf"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*a], check=True)
def seg(src, a, d, out, grade, z=0.0, punch=True, flash=True, speed=1.0, vertical_src=False):
    crop = "null" if vertical_src else "crop=ih*9/16:ih"
    pre = f"setpts=PTS/{speed}," if speed != 1 else ""
    # Punch: startet 7 % groesser und faellt in 0,25 s auf 100 %, danach langsamer Push-in um z
    s = f"(1.05+{0.07 if punch else 0}*max(0\\,1-t/0.25)+{z}*t/{d})"
    vf = (f"{pre}hqdn3d=1.5:1.5:3:3,{crop},scale=1080:1920:flags=lanczos,setsar=1,"
          f"scale=w='trunc(1080*{s}/2)*2':h='trunc(1920*{s}/2)*2':eval=frame:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)/2,"
          f"{grade},cas=0.6,noise=alls=4:allf=t,fps=30" + (",eq=brightness='0.32*max(0\\,1-t/0.08)':eval=frame" if flash else "") + ",format=yuv420p")
    run("-ss",str(a),"-i",src,"-t",str(d*speed),"-an","-vf",vf,"-c:v","libx264","-preset","slow","-crf","15",out)
def build(name, segs, texts, audio, grade, outdir, endcard=None):
    os.makedirs(outdir, exist_ok=True); parts=[]; t=0.0; marks={}
    for k, sg in enumerate(segs):
        p=f"{outdir}/_{name}_{k}.mp4"
        seg(sg["src"], sg["a"], sg["d"], p, sg.get("grade", grade), sg.get("z",0), sg.get("punch",True), sg.get("flash",True), sg.get("speed",1), sg.get("vert",False))
        if "mark" in sg: marks[sg["mark"]] = t
        parts.append(p); t += sg["d"]
    total=t
    lst=f"{outdir}/_{name}.txt"; open(lst,"w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    vid=f"{outdir}/_{name}_v.mp4"; run("-f","concat","-safe","0","-i",lst,"-c","copy",vid)
    dts=[]
    for lines,t0,t1 in texts:
        t0 = marks.get(t0,t0); t1 = marks.get(t1,t1) if t1 is not None else None
        en = f"between(t,{t0},{t1})" if t1 is not None else f"gte(t,{t0})"
        for i,ln in enumerate(lines):
            s=ln.replace("'", "\u2019").replace(":", "\\:").replace(",", "\\,")
            dts.append(f"drawtext=fontfile='{F}':text='{s}':fontsize=62:fontcolor=white:borderw=1:bordercolor=black@0.4:shadowcolor=black@0.75:shadowx=3:shadowy=3:x=(w-text_w)/2:y={560+i*80}:enable='{en}'")
    if endcard:
        t0 = total-1.6
        dts.append(f"drawbox=x=0:y=ih*0.42:w=iw:h=ih*0.16:color=black@0.55:t=fill:enable='gte(t,{t0})'")
        s=endcard.replace(":", "\\:")
        dts.append(f"drawtext=fontfile='{FB}':text='{s}':fontsize=84:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2:enable='gte(t,{t0})'")
    asrc, ast = audio
    run("-i",vid,"-ss",str(ast),"-i",asrc,"-map","0:v","-map","1:a","-t",str(total),*(["-vf",",".join(dts)] if dts else []),
        "-af","loudnorm=I=-14:TP=-1.5","-c:v","libx264","-preset","medium","-crf","18","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{outdir}/{name}.mp4")
    import json
    with open(os.path.join(outdir,'ledger.jsonl'),'a') as L:
        for sg in segs: L.write(json.dumps(dict(clip=name.replace('_base_',''),src=os.path.basename(sg['src']),a=sg['a'],b=round(sg['a']+sg['d']*sg.get('speed',1),2)))+'\n')
    for p in parts+[lst,vid]: os.remove(p)
    print(name, round(total,2), marks)
    return total, marks
