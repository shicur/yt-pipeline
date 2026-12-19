"""Letterbox-Renderer: ganzes Querformat-Bild, schwarz oben/unten, kleiner Text direkt ueber dem Bild,
End-Karte im unteren Schwarz. HUD-Material (9-min B-roll) wird nur unten um die Spielleiste beschnitten."""
import subprocess, os, json, html, re
from clip_text import words_svg, wrap
FW, FH = 1080, 608          # Bildgroesse im Hochformat
Y0 = (1920-FH)//2 - 40      # Bild leicht ueber der Mitte (Platz fuer TikTok-Caption unten)
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*a], check=True)
def seg(src, a, d, out, grade, z=0.0, punch=False, flash=False, speed=1.0, hud=False):
    pre = f"setpts=PTS/{speed}," if speed != 1 else ""
    crop = "crop=iw*0.80:ih*0.80:iw*0.10:ih*0.035," if hud else ""
    s = f"(1+{0.06 if punch else 0}*max(0\\,1-t/0.25)+{z}*t/{d})"
    vf = (f"{pre}hqdn3d=1.5:1.5:3:3,{crop}scale={FW}:{FH}:flags=lanczos,setsar=1,"
          f"scale=w='trunc({FW}*{s}/2)*2':h='trunc({FH}*{s}/2)*2':eval=frame:flags=lanczos,crop={FW}:{FH}:(iw-{FW})/2:(ih-{FH})/2,"
          f"{grade},cas=0.5,fps=30" + (",eq=brightness='0.28*max(0\\,1-t/0.08)':eval=frame" if flash else "") +
          f",pad=1080:1920:0:{Y0}:black,format=yuv420p")
    run("-ss",str(a),"-i",src,"-t",str(d*speed),"-an","-vf",vf,"-c:v","libx264","-preset","slow","-crf","15",out)
def bal(lines, mx=30):
    out=[]
    for l in lines:
        if len(l)<=mx: out.append(l); continue
        w=l.split(" "); best=None
        for i in range(1,len(w)):
            a=" ".join(w[:i]); b=" ".join(w[i:]); sc=max(len(a),len(b))
            if best is None or sc<best[0]: best=(sc,a,b)
        out+= [best[1],best[2]]
    return out
STYLE='tiktok'
def text_png(lines, path, size=54):
    if STYLE=='tiktok': return text_png_tt(lines, path)
    lines = bal(lines); ml = max(len(l) for l in lines)
    size = min(size, int(980/(0.6*ml))); gap = int(size*1.28)
    base = Y0 - 34 - (len(lines)-1)*gap    # letzte Zeile endet knapp ueber dem Bild
    t = "".join(f'<text x="540" y="{base+i*gap}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{size}" fill="#FFFFFF">{words_svg(l)}</text>' for i,l in enumerate(lines))
    open(path+".svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{t}</svg>')
    subprocess.run(["rsvg-convert",path+".svg","-o",path],check=True)
def end_png(name, path):
    if STYLE=='tiktok': return text_png_tt(["Trollheim: Gnomes \U0001F344 on Steam"], path, below=True)
    y = Y0+FH+120
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">
<text x="540" y="{y}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="68" fill="#FFFFFF" letter-spacing="1">{html.escape(name)}</text>
<text x="540" y="{y+62}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="30" fill="#FFD84A" letter-spacing="5">EARLY ACCESS ON STEAM · CO-OP UP TO 8</text></svg>'''
    open(path+".svg","w").write(svg); subprocess.run(["rsvg-convert",path+".svg","-o",path],check=True)
def make(name, segs, texts, audio, grade, outdir="out", endcard=None):
    os.makedirs(outdir, exist_ok=True); parts=[]; t=0.0; marks={}
    for k, sg in enumerate(segs):
        p=f"{outdir}/_{name}_{k}.mp4"
        seg(sg["src"], sg["a"], sg["d"], p, sg.get("grade",grade), sg.get("z",0), sg.get("punch",False), sg.get("flash",False), sg.get("speed",1), sg.get("hud",False))
        if "mark" in sg: marks[sg["mark"]] = t
        parts.append(p); t += sg["d"]
    total=t
    lst=f"{outdir}/_{name}.txt"; open(lst,"w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    vid=f"{outdir}/_{name}_v.mp4"; run("-f","concat","-safe","0","-i",lst,"-c","copy",vid)
    asrc, ast = audio
    base=f"{outdir}/{name}_ohne_text.mp4"
    run("-i",vid,"-ss",str(ast),"-i",asrc,"-map","0:v","-map","1:a","-t",str(total),"-af","loudnorm=I=-14:TP=-1.5",
        "-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",base)
    layers=[]
    for k,(lines,t0,t1) in enumerate(texts):
        t0=marks.get(t0,t0); t1=marks.get(t1,t1) if t1 is not None else total
        p=f"{outdir}/_t{k}.png"; text_png(lines,p); layers.append((p,t0,t1,True))
    if endcard:
        p=f"{outdir}/_end.png"; end_png(endcard,p); layers.append((p,total-2.0,total,False))
    args=["ffmpeg","-v","error","-y","-i",base]; fc=[]; cur="0:v"
    for i,(p,t0,t1,pop) in enumerate(layers):
        args+=["-loop","1","-t",f"{total}","-i",p]
        fc.append(f"[{i+1}:v]format=rgba,fade=in:st={t0}:d=0.14:alpha=1[l{i}]")
        y=f"'if(lt(t,{t0}+0.18),20*(1-(t-{t0})/0.18),0)'" if (pop and STYLE!='tiktok') else "0"
        fc.append(f"[{cur}][l{i}]overlay=x=0:y={y}:enable='between(t,{t0},{t1})'[v{i}]"); cur=f"v{i}"
    args+=["-filter_complex",";".join(fc),"-map",f"[{cur}]","-map","0:a","-c:v","libx264","-preset","slow","-crf","16","-c:a","copy","-movflags","+faststart",f"{outdir}/{name}.mp4"]
    subprocess.run(args,check=True)
    with open(os.path.join(outdir,'ledger.jsonl'),'a') as L:
        for sg in segs: L.write(json.dumps(dict(clip=name,src=os.path.basename(sg['src']),a=sg['a'],b=round(sg['a']+sg['d']*sg.get('speed',1),2)))+'\n')
    for p in parts+[lst,vid]: os.remove(p)
    for f in os.listdir(outdir):
        if f.startswith("_t") or f.startswith("_end"): os.remove(os.path.join(outdir,f))
    print(name, round(total,2), marks)

def text_png_tt(lines, path, size=46, below=False):
    """TikTok-'Classic'-Look: DM Sans 600, rein weiss, keine Kontur, Emoji farbig (Pillow)."""
    from PIL import Image, ImageDraw, ImageFont
    import unicodedata
    F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf',size)
    F.set_variation_by_axes([24,600])
    EF=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
    def is_emo(ch): return ord(ch)>0x2500 and unicodedata.category(ch) in ('So','Sk')
    lines = bal(lines, 34); gap = int(size*1.3)
    img = Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(img)
    base = (Y0+FH+80) if below else (Y0 - 50 - (len(lines)-1)*gap)
    es = int(size*1.05)
    for i,l in enumerate(lines):
        runs=[]; cur=""
        for ch in l:
            if is_emo(ch):
                if cur: runs.append(("t",cur)); cur=""
                runs.append(("e",ch))
            elif ord(ch)==0xFE0F: continue
            else: cur+=ch
        if cur: runs.append(("t",cur))
        widths=[F.getlength(r) if k=="t" else es for k,r in runs]
        x=(1080-sum(widths))/2; y=base+i*gap
        for (k,r),w in zip(runs,widths):
            if k=="t": d.text((x,y),r,font=F,fill=(255,255,255,255),anchor="ls")
            else:
                em=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(em).text((0,0),r,font=EF,embedded_color=True)
                em=em.crop(em.getbbox()).resize((es,es),Image.LANCZOS); img.alpha_composite(em,(int(x),int(y-es*0.85)))
            x+=w
    img.save(path)
