import lb, os, subprocess
lb.STYLE='tiktok'
lb.text_png = lambda lines,p,size=46: lb.text_png_tt(lines,p)
_eo = lb.end_png
SRC="../sr/r1.mp4"; CROP="crop=825:555:115:0,"
orig_seg=lb.seg
def seg(src,a,d,out,grade,z=0,punch=False,flash=False,speed=1,hud=False):
    c=CROPS.get(a,CROP)
    vf=(f"{c}hqdn3d=1.5:1.5:3:3,scale={lb.FW}:-2:flags=lanczos,setsar=1,crop={lb.FW}:{lb.FH}:0:(ih-{lb.FH})/2,"
        f"{grade},cas=0.5,fps=30,pad=1080:1920:0:{lb.Y0}:black,format=yuv420p")
    lb.run("-ss",str(a),"-i",src,"-t",str(d),"-an","-vf",vf,"-c:v","libx264","-preset","slow","-crf","15",out)
lb.seg=seg
CROPS={193.0:"crop=684:385:115:20,scale=1080:608,"}
segs=[dict(src=SRC,a=161.5,d=8.9),dict(src=SRC,a=172.8,d=5.2,mark="B"),dict(src=SRC,a=188.0,d=4.9,mark="C"),dict(src=SRC,a=193.0,d=1.8,mark="D")]
# Ton: dieselben Fenster wie das Bild, Stimme des Streamers bleibt synchron
os.makedirs("out",exist_ok=True)
fc=";".join(f"[0:a]atrim={s['a']}:{s['a']+s['d']},asetpts=PTS-STARTPTS[a{i}]" for i,s in enumerate(segs))
fc+=";"+"".join(f"[a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-filter_complex",fc,"-map","[o]","-c:a","pcm_s16le","out/_c3a.wav"],check=True)
texts=[(["he said this game was peaceful.."],0,3.2),(["then the locals showed up 💀"],3.2,"B"),(["RUN."],"B","C"),(["he did NOT make it 😭"],"C",None)]
lb.make("trollheim_c3_streamer_ambush",segs,texts,("out/_c3a.wav",0),"eq=contrast=1.04:saturation=1.06",endcard="tt")
