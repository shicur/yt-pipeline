import sys; sys.path.insert(0,'.')
from clip_text import make
S="../troll/src.mp4"
M="eq=gamma=1.35:saturation=1.15:contrast=1.08,vignette=PI/5"
C="eq=gamma=1.28:saturation=1.22:contrast=1.06,colorbalance=rs=0.06:gs=0.02:bs=-0.06:rm=0.05:bm=-0.04,vignette=PI/5"
only=sys.argv[1:]
def go(n,*a,**k):
    if not only or any(o in n for o in only): make(n,*a,**k)
go("trollheim_1_trailer", [
  dict(src=S,a=320.0,d=0.8,flash=False,z=0.04),
  dict(src=S,a=308.6,d=1.3,mark="story"), dict(src=S,a=519.6,d=1.3), dict(src=S,a=424.8,d=1.3,grade=C), dict(src=S,a=343.4,d=1.3),
  dict(src=S,a=317.4,d=6.4,z=0.10,mark="R"), dict(src=S,a=323.8,d=1.8,punch=False,flash=False)],
  [(["POV: you just found","THE game"],"story",None)], (S,316.0), M, endcard="TROLLHEIM: GNOMES")
go("trollheim_2_chase", [
  dict(src=S,a=319.2,d=0.8,flash=False),
  dict(src=S,a=317.6,d=3.0,z=0.08,mark="story"), dict(src=S,a=340.8,d=3.2), dict(src=S,a=344.0,d=3.2,speed=1.1),
  dict(src=S,a=135.0,d=4.0,grade=C,z=0.08,mark="R")],
  [(["RAN for my LIFE","from this guy..."],"story","R"), (["...just to make","DINNER on my roof"],"R",None)], (S,340.0), M, endcard="TROLLHEIM: GNOMES")
go("trollheim_3_glide_zipline", [
  dict(src=S,a=521.5,d=0.8,flash=False),
  dict(src=S,a=504.0,d=3.8,mark="story"), dict(src=S,a=519.0,d=3.6,speed=1.15,mark="R",z=0.05), dict(src=S,a=523.2,d=3.8,speed=1.15)],
  [(["you can GLIDE","on a leaf..."],"story","R"), (["...and ZIPLINE","through the forest"],"R",None)], (S,519.0), M, endcard="TROLLHEIM: GNOMES")
go("trollheim_4_dream_life", [
  dict(src=S,a=531.0,d=0.9,grade=C,punch=False,flash=False,z=0.05),
  dict(src=S,a=424.6,d=2.6,grade=C,punch=False,flash=False,z=0.06,mark="story"), dict(src=S,a=134.4,d=2.6,grade=C,punch=False,flash=False,z=0.06),
  dict(src=S,a=472.0,d=2.8,grade=C,punch=False,flash=False,z=0.06), dict(src=S,a=530.0,d=3.0,grade=C,punch=False,flash=False,z=0.06)],
  [(["POV: you\u2019re a FANTASY nerd","and this is your DREAM life"],0,None)], (S,424.6), C, endcard="TROLLHEIM: GNOMES")
# NEU 5: Blumen pfluecken -> riesiger Troll stapft vorbei
go("trollheim_5_troll_walkby", [
  dict(src=S,a=416.0,d=0.8,flash=False),
  dict(src=S,a=494.0,d=2.4,z=0.06,mark="story"), dict(src=S,a=499.2,d=1.6,z=0.04),
  dict(src=S,a=413.6,d=5.0,speed=0.8,z=0.08,mark="R"), dict(src=S,a=417.8,d=1.8,punch=False,flash=False)],
  [(["just picking FLOWERS","minding my business..."],"story","R"), (["...when THIS walked","right past me"],"R",None)], (S,412.0), M, endcard="TROLLHEIM: GNOMES")
# NEU 6: dunkle Treppe -> versteckte Gnom-Siedlung
go("trollheim_6_hidden_village", [
  dict(src=S,a=461.0,d=0.9,grade=C,flash=False,z=0.04),
  dict(src=S,a=446.0,d=2.2,mark="story",z=0.05), dict(src=S,a=450.0,d=3.0,z=0.08), dict(src=S,a=454.6,d=1.4,grade=C),
  dict(src=S,a=458.0,d=2.5,grade=C,mark="R",z=0.05), dict(src=S,a=460.5,d=1.7,grade=C,punch=False,flash=False,z=0.05)],
  [(["climbed some creepy","stairs in the DARK..."],"story","R"), (["...and found a HIDDEN","gnome VILLAGE"],"R",None)], (S,446.0), M, endcard="TROLLHEIM: GNOMES")
