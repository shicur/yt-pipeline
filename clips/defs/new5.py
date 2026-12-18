import sys; sys.path.insert(0,'.')
from clip_text import make
from clip_edit import build
S="../troll/src.mp4"; W="../weeknd/src/"
M="eq=gamma=1.35:saturation=1.15:contrast=1.08,vignette=PI/5"
C="eq=gamma=1.28:saturation=1.22:contrast=1.06,colorbalance=rs=0.06:gs=0.02:bs=-0.06:rm=0.05:bm=-0.04,vignette=PI/5"
G="eq=gamma=1.15:saturation=1.15:contrast=1.06"
E="TROLLHEIM: GNOMES"
clips = {
 "trollheim_7_lotr_friend": ([
  dict(src=S,a=320.0,d=0.9,flash=False,z=0.04),
  dict(src=S,a=129.0,d=1.2,mark="story"), dict(src=S,a=521.0,d=1.2), dict(src=S,a=405.0,d=1.2),
  dict(src=S,a=459.0,d=1.2,grade=C), dict(src=S,a=531.0,d=1.2,grade=C), dict(src=S,a=415.0,d=1.4),
  dict(src=S,a=322.0,d=3.2,z=0.10,punch=False)],
  [(["send this to your","LOTR obsessed friend"],0,None)], (S,316.0), M),
 "trollheim_8_hunted": ([
  dict(src=S,a=318.6,d=0.8,flash=False,z=0.04),
  dict(src=S,a=100.0,d=2.0,z=0.06,mark="story"), dict(src=S,a=104.0,d=1.8),
  dict(src=S,a=342.0,d=2.4,speed=1.1), dict(src=S,a=346.0,d=2.0),
  dict(src=S,a=320.0,d=3.2,z=0.10,mark="R")],
  [(["POV: a dark fantasy CO-OP game","where giant TROLLS hunt you"],0,None)], (S,340.0), M),
 "trollheim_9_tiny": ([
  dict(src=S,a=415.5,d=0.8,flash=False),
  dict(src=S,a=12.0,d=2.0,z=0.06,mark="story"), dict(src=S,a=128.0,d=1.8,z=0.05), dict(src=S,a=496.0,d=1.6),
  dict(src=S,a=413.8,d=4.4,speed=0.8,z=0.08,mark="R"), dict(src=S,a=417.6,d=1.8,punch=False,flash=False)],
  [(["VALHEIM meets GROUNDED..."],"story","R"), (["...but you\u2019re a tiny GNOME"],"R",None)], (S,412.0), M),
}
only=sys.argv[1:]
for n,(segs,texts,aud,gr) in clips.items():
    if only and not any(o in n for o in only): continue
    make(n,segs,texts,aud,gr,endcard=E)
    build(n+"_ohne_text",segs,[],aud,gr,"out")
# GTA-Story
segsC=[dict(src=W+"gta_h.mp4",a=25.0,d=0.9,flash=False,z=0.05),
  dict(src=W+"gta_h.mp4",a=0.3,d=2.0,z=0.06,mark="story"), dict(src=W+"gta_h.mp4",a=8.0,d=1.6),
  dict(src=W+"gta_h.mp4",a=4.0,d=2.2,mark="L",z=0.05), dict(src=W+"gta_h.mp4",a=19.2,d=1.6),
  dict(src=W+"gta_h.mp4",a=22.0,d=1.6,mark="R",z=0.04), dict(src=W+"gta_h.mp4",a=27.0,d=3.0,z=0.08)]
if not only or "weeknd" in only:
    make("weeknd_C_one_call", segsC,
      [(["jason\u2019s locked up..."],"story","L"), (["...lucia makes ONE call..."],"L","R"), (["...and sends HIM"],"R",None)],
      (W+"gta_h.mp4",0), G)
