"""v4: Text als gerenderte PNG-Ebenen (Montserrat Bold, weisser Text, schwarze Kontur + weicher Schatten,
CAPS-Woerter gelb), Pop-in-Animation, End-Karte mit Spielname + 'on Steam'."""
import subprocess, os, re, html
from clip_edit import build
FONT="Montserrat"
def words_svg(line):
    out=[]
    for w in line.split(" "):
        core=re.sub(r"[^A-Za-z0-9]","",w)
        hl = len(core)>=2 and core.isupper() and core not in ("POV","GTA")
        e=html.escape(w)
        out.append(f'<tspan fill="#FFD84A">{e}</tspan>' if hl else e)
    return " ".join(out)
def wrap(lines, mx=30):
    out=[]
    for l in lines:
        cur=""
        for w in l.split(" "):
            if cur and len(cur)+1+len(w)>mx: out.append(cur); cur=w
            else: cur=(cur+" "+w).strip()
        out.append(cur)
    return out
def text_png(lines, path, y0=600, size=64, gap=84):
    lines=wrap(lines); ml=max(len(l) for l in lines)
    size=min(size,int(900/(0.6*ml))); gap=int(size*1.3)
    t="".join(f'<text x="540" y="{y0+i*gap}" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="{size}" fill="#FFFFFF" stroke="#000000" stroke-width="10" stroke-linejoin="round" paint-order="stroke" filter="url(#s)">{words_svg(l)}</text>' for i,l in enumerate(lines))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs><filter id="s" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity="0.55"/></filter></defs>{t}</svg>'''
    open(path+".svg","w").write(svg); subprocess.run(["rsvg-convert",path+".svg","-o",path],check=True)
def end_png(name, path):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="0.5" stop-color="#000" stop-opacity="0.62"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<filter id="s"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#000" flood-opacity="0.7"/></filter></defs>
<rect x="0" y="720" width="1080" height="480" fill="url(#g)"/>
<text x="540" y="975" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="76" fill="#FFFFFF" letter-spacing="1" filter="url(#s)">{html.escape(name)}</text>
<text x="540" y="1050" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="40" fill="#FFD84A" letter-spacing="6" filter="url(#s)">OUT NOW ON STEAM</text></svg>'''
    open(path+".svg","w").write(svg); subprocess.run(["rsvg-convert",path+".svg","-o",path],check=True)
def make(name, segs, texts, audio, grade, outdir="out", endcard=None):
    os.makedirs(outdir,exist_ok=True)
    total, marks = build("_base_"+name, segs, [], audio, grade, outdir)
    base=f"{outdir}/_base_{name}.mp4"
    layers=[]
    for k,(lines,t0,t1) in enumerate(texts):
        t0=marks.get(t0,t0); t1=marks.get(t1,t1) if t1 is not None else total
        if endcard: t1=min(t1,total-1.7)
        p=f"{outdir}/_t{k}.png"; text_png(lines,p); layers.append((p,t0,t1,True))
    if endcard:
        p=f"{outdir}/_end.png"; end_png(endcard,p); layers.append((p,total-1.7,total,False))
    args=["ffmpeg","-v","error","-y","-i",base]; fc=[]; cur="0:v"
    for i,(p,t0,t1,pop) in enumerate(layers):
        args+=["-loop","1","-t",f"{total}","-i",p]
        fc.append(f"[{i+1}:v]format=rgba,fade=in:st={t0}:d=0.14:alpha=1[l{i}]")
        y=f"'if(lt(t,{t0}+0.18),28*(1-(t-{t0})/0.18),0)'" if pop else "0"
        fc.append(f"[{cur}][l{i}]overlay=x=0:y={y}:enable='between(t,{t0},{t1})'[v{i}]"); cur=f"v{i}"
    args+=["-filter_complex",";".join(fc),"-map",f"[{cur}]","-map","0:a","-c:v","libx264","-preset","medium","-crf","18","-c:a","copy","-movflags","+faststart","-shortest",f"{outdir}/{name}.mp4"]
    subprocess.run(args,check=True); os.replace(base, f"{outdir}/{name}_ohne_text.mp4")
    for f in os.listdir(outdir):
        if f.startswith("_t") or f.startswith("_end"): os.remove(os.path.join(outdir,f))
