# Vollbild-Renderer (9:16 Crop aus 16:9), großer Text oben – Test-Format nach Konkurrenz-Analyse 21.12
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
FONT="/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf"
EMO="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def run(*a): subprocess.run(["ffmpeg","-v","error","-y",*a],check=True)
def txt_png(lines,path,size=66,y_center=560):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(FONT,size); 
    try: f.set_variation_by_axes([32,700])
    except Exception: pass
    import unicodedata
    lh=int(size*1.18); total=lh*len(lines); y=y_center-total//2
    for ln in lines:
        # Emoji separat rendern
        parts=[]; buf=""
        for ch in ln:
            if ord(ch)>0x2500 and ch not in "’‘“”…–—": 
                if buf: parts.append(("t",buf)); buf=""
                parts.append(("e",ch))
            else: buf+=ch
        if buf: parts.append(("t",buf))
        widths=[]
        for k,s in parts:
            widths.append(int(size*1.15) if k=="e" else int(d.textlength(s,font=f)))
        x=(1080-sum(widths))//2
        for (k,s),w in zip(parts,widths):
            if k=="t":
                d.text((x,y),s,font=f,fill="white",stroke_width=3,stroke_fill=(0,0,0,170))
            else:
                ef=ImageFont.truetype(EMO,109); e=Image.new("RGBA",(136,128),(0,0,0,0))
                ImageDraw.Draw(e).text((0,0),s,font=ef,embedded_color=True)
                e=e.resize((int(size*1.1),int(size*1.04)),Image.LANCZOS); im.alpha_composite(e,(x,y+int(size*0.08)))
            x+=w
        y+=lh
    im.save(path)
def make(name,segs,texts,src,grade="eq=contrast=1.05:saturation=1.08:gamma=1.15",out="out"):
    os.makedirs(out,exist_ok=True); parts=[]
    for i,s in enumerate(segs):
        p=f"{out}/_{name}_{i}.mp4"; cx=s.get("cx",656)
        vf=f"crop=608:1080:{cx}:0,hqdn3d=1.5:1.5:3:3,scale=1080:1920:flags=lanczos,{grade},cas=0.5,fps=30,format=yuv420p"
        run("-ss",str(s["a"]),"-i",src,"-t",str(s["d"]),"-vf",vf,"-af","aresample=48000","-c:v","libx264","-preset","slow","-crf","16","-c:a","aac","-b:a","192k",p); parts.append(p)
    lst=f"{out}/_{name}.txt"; open(lst,"w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    base=f"{out}/{name}_ohne_text.mp4"; run("-f","concat","-safe","0","-i",lst,"-c","copy",base)
    # Text-Overlays
    inp=["-i",base]; fc="[0:v]"; last="[0:v]"
    for i,(lines,t0,t1) in enumerate(texts):
        png=f"{out}/_{name}_t{i}.png"; txt_png(lines,png); inp+=["-i",png]
        nxt=f"[v{i}]"; fc_part=f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{t0},{t1})'{nxt}"
        fc = fc_part if i==0 else fc+";"+fc_part; last=nxt
    run(*inp,"-filter_complex",fc,"-map",last,"-map","0:a","-c:v","libx264","-preset","slow","-crf","16","-c:a","copy",f"{out}/{name}.mp4")
