import sys; sys.path.insert(0,'.')
from clip_letterbox import make
B9="../troll/src.mp4"
D="eq=gamma=1.3:saturation=1.1:contrast=1.08"
DN="eq=gamma=1.6:saturation=1.05:contrast=1.1"
E="TROLLHEIM: GNOMES"
only=sys.argv[1:]
def go(n,*a,**k):
    if not only or any(o in n for o in only): make(n,*a,**k)
# C1: am Troll-Lagerfeuer vorbeischleichen -> er bemerkt dich -> Flucht -> knapp nach Hause
go("trollheim_c1_troll_chase", [
  dict(src=B9,a=316.0,d=1.6,hud=True,grade=DN),
  dict(src=B9,a=317.0,d=3.0,hud=True), dict(src=B9,a=320.2,d=3.2,hud=True,mark="N"),
  dict(src=B9,a=326.0,d=2.6,hud=True,grade=DN),
  dict(src=B9,a=329.2,d=3.0,hud=True,grade=DN,mark="R"), dict(src=B9,a=341.2,d=3.4,hud=True),
  dict(src=B9,a=348.0,d=3.0,hud=True,mark="H")],
  [(["tried to sneak past","a TROLL\u2019s campfire..."],0,"N"), (["...he NOTICED me"],"N","R"), (["RUN."],"R","H"), (["...made it home. BARELY."],"H",None)],
  (B9,316.0), D, endcard=E)
# C2: Blumen pfluecken -> Feen sind nicht freundlich -> Flucht -> sie folgt dir
go("trollheim_c2_fairies", [
  dict(src=B9,a=494.0,d=3.4,hud=True),
  dict(src=B9,a=498.0,d=3.4,hud=True,mark="P"),
  dict(src=B9,a=504.6,d=3.2,hud=True,mark="R"),
  dict(src=B9,a=509.8,d=4.2,hud=True,mark="F"), dict(src=B9,a=514.6,d=3.2,hud=True)],
  [(["just picking FLOWERS in the forest..."],0,"P"), (["...turns out the FAIRIES here","are NOT friendly"],"P","R"), (["so I flew away..."],"R","F"), (["...she FOLLOWED me"],"F",None)],
  (B9,494.0), D, endcard=E)
