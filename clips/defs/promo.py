import sys; sys.path.insert(0,'.')
from clip_letterbox import make
B3="b3.mp4"; B9="../troll/src.mp4"; TL="tl.mp4"
W="eq=gamma=1.15:saturation=1.15:contrast=1.06"
N="eq=gamma=2.0:saturation=1.0:contrast=1.12,colorbalance=bs=0.04:bm=0.02"
D="eq=gamma=1.25:saturation=1.1:contrast=1.06"
T="eq=gamma=1.55:saturation=1.1:contrast=1.08"
E="TROLLHEIM: GNOMES"
only=sys.argv[1:]
def go(n,*a,**k):
    if not only or any(o in n for o in only): make(n,*a,**k)

# P1 Bauen: Baumhaus bauen -> einrichten -> ganzes Dorf
go("trollheim_p1_build", [
  dict(src=TL,a=3.0,d=3.0,grade=T),
  dict(src=B9,a=160.5,d=3.0,hud=True,grade=D), dict(src=B9,a=172.0,d=3.0,hud=True,grade=D),
  dict(src=B9,a=369.0,d=3.0,hud=True,grade=D,mark="deco"), dict(src=B9,a=375.2,d=1.8,hud=True,grade=D), dict(src=TL,a=13.0,d=2.2,grade=T),
  dict(src=TL,a=19.0,d=4.0,grade=T,mark="V")],
  [(["in this game you can build your own treehouse..."],0,"deco"), (["make it super cozy..."],"deco","V"), (["and turn it into a whole village with friends \U0001F333"],"V",None)],
  (TL,2.0), T, endcard=E)

# P2 Open World: riesiger Wald -> gleiten -> versteckte Doerfer
go("trollheim_p2_open_world", [
  dict(src=B3,a=54.5,d=2.0), dict(src=B3,a=88.0,d=2.2), dict(src=B3,a=92.0,d=3.0),
  dict(src=B9,a=395.0,d=3.0,hud=True,grade="eq=gamma=1.6:saturation=1.1:contrast=1.08",mark="G"), dict(src=B3,a=121.0,d=3.0,grade=N),
  dict(src=B3,a=139.5,d=2.5,grade=N,mark="V"), dict(src=B3,a=143.0,d=3.0)],
  [(["explore a giant open world as a tiny gnome..."],0,"G"), (["glide through the trees..."],"G","V"), (["and discover hidden villages \U0001F344"],"V",None)],
  (B3,86.0), W, endcard=E)

# P3 Trolle: LOTR-Vergleich -> du bist winzig -> die Trolle sind echt
go("trollheim_p3_lotr_trolls", [
  dict(src=B3,a=8.0,d=2.5,grade=N), dict(src=B3,a=36.0,d=2.4,grade=N), dict(src=B9,a=120.0,d=2.4,hud=True,grade=D),
  dict(src=B3,a=125.5,d=2.6,mark="G"),
  dict(src=B3,a=99.4,d=2.6,speed=0.8,mark="T"), dict(src=B3,a=130.5,d=2.0), dict(src=B9,a=413.6,d=4.0,speed=0.75,hud=True,grade=D)],
  [(["imagine lord of the rings..."],0,"G"), (["but you\u2019re a tiny gnome.."],"G","T"), (["and the TROLLS are real \U0001F480"],"T",None)],
  (B3,8.0), W, endcard=E)

# P4 Cozy Co-op: cozy co-op game im magischen Wald -> mit bis zu 8 Freunden
go("trollheim_p4_cozy_coop", [
  dict(src=B3,a=94.0,d=2.2), dict(src=B3,a=108.5,d=2.2), dict(src=B9,a=531.0,d=3.0,hud=True,grade=D),
  dict(src=B9,a=459.0,d=3.2,hud=True,grade=D,mark="F"), dict(src=B3,a=147.0,d=2.2), dict(src=TL,a=26.0,d=3.0,grade=T)],
  [(["pov: you found a cozy co-op game set in a magical forest"],0,"F"), (["play it with up to 8 friends \U0001F344"],"F",None)],
  (B3,93.0), W, endcard=E)

# P5 If you like: Survival-Crafting -> Magie -> Freunde
go("trollheim_p5_if_you_like", [
  dict(src=B9,a=135.0,d=2.0,hud=True,grade=D), dict(src=B9,a=140.0,d=2.2,hud=True,grade=D), dict(src=B9,a=156.0,d=3.0,hud=True,grade=D),
  dict(src=B3,a=104.4,d=1.4,grade=N,mark="M"), dict(src=B3,a=105.8,d=2.2,grade=N), dict(src=B9,a=504.0,d=2.6,hud=True,grade=D),
  dict(src=B9,a=519.5,d=3.2,hud=True,grade=D,mark="F")],
  [(["if you like survival crafting games..."],0,"M"), (["with a little bit of magic..."],"M","F"), (["you NEED to try this with friends"],"F",None)],
  (B3,104.0), W, endcard=E)
