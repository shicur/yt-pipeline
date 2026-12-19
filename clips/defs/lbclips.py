import sys; sys.path.insert(0,'.')
from clip_letterbox import make
B3="b3.mp4"; B9="../troll/src.mp4"; GH="../weeknd/src/gta_h.mp4"
W="eq=gamma=1.15:saturation=1.15:contrast=1.06"                 # warm, Fackel
N="eq=gamma=1.85:saturation=1.0:contrast=1.15,colorbalance=bs=0.04:bm=0.02"   # Nacht, aufgehellt, kuehl
D="eq=gamma=1.3:saturation=1.1:contrast=1.08"                    # 9-min Material
G="eq=gamma=1.15:saturation=1.15:contrast=1.06"
E="TROLLHEIM: GNOMES"
only=sys.argv[1:]
def go(n,*a,**k):
    if not only or any(o in n for o in only): make(n,*a,**k)

# LB1 creepy: Pilze sammeln -> Troll taucht hinter dir auf
go("trollheim_lb1_behind_you", [
  dict(src=B3,a=101.0,d=0.8,flash=False,z=0.05),
  dict(src=B3,a=86.0,d=2.2,z=0.05,mark="story"), dict(src=B3,a=93.0,d=2.2,z=0.04),
  dict(src=B3,a=97.6,d=2.0,punch=False,flash=False,z=0.04),
  dict(src=B3,a=99.6,d=2.4,speed=0.8,z=0.14,mark="R",flash=False),
  dict(src=B3,a=130.4,d=2.0,z=0.08)],
  [(["just collecting MUSHROOMS at night..."],"story","R"), (["...don\u2019t look BEHIND you"],"R",None)], (B3,95.0), W, endcard=E)

# LB2 creepy: nachts durch den Wald -> du bist NICHT allein
go("trollheim_lb2_not_alone", [
  dict(src=B3,a=68.0,d=0.9,flash=False,z=0.06),
  dict(src=B3,a=26.0,d=2.4,z=0.05,punch=False,flash=False,mark="story"), dict(src=B3,a=40.4,d=2.0,z=0.04,punch=False,flash=False),
  dict(src=B3,a=59.0,d=2.0,z=0.05,punch=False,flash=False),
  dict(src=B9,a=505.4,d=1.8,z=0.06,hud=True,grade=D,mark="R"), dict(src=B9,a=509.8,d=2.8,z=0.08,hud=True,grade=D)],
  [(["walking home through the woods at night..."],"story","R"), (["...when you realize you\u2019re NOT alone"],"R",None)], (B3,20.0), N, endcard=E)

# LB3 Silhouette: der Wald wird still -> riesiger Troll am Horizont
go("trollheim_lb3_horizon", [
  dict(src=B9,a=416.0,d=0.8,flash=False,hud=True,grade=D),
  dict(src=B3,a=8.0,d=2.4,z=0.05,punch=False,flash=False,mark="story"), dict(src=B3,a=36.0,d=2.4,z=0.05,punch=False,flash=False),
  dict(src=B9,a=408.0,d=1.8,hud=True,grade=D),
  dict(src=B9,a=413.4,d=5.2,speed=0.75,z=0.06,hud=True,grade=D,mark="R",flash=False)],
  [(["the forest goes completely QUIET..."],"story","R"), (["...when HE walks by"],"R",None)], (B9,410.0), N, endcard=E)

# LB4 cozy explore: cozy co-op game im magischen Wald
go("trollheim_lb4_cozy_forest", [
  dict(src=B3,a=94.0,d=0.9,flash=False,z=0.04),
  dict(src=B3,a=54.5,d=2.0,mark="story",z=0.04,punch=False,flash=False), dict(src=B3,a=88.5,d=2.0,z=0.04,punch=False,flash=False),
  dict(src=B3,a=125.5,d=2.0,z=0.05,punch=False,flash=False), dict(src=B3,a=112.0,d=1.8,z=0.04,punch=False,flash=False),
  dict(src=B3,a=143.0,d=2.0,z=0.05,punch=False,flash=False), dict(src=B3,a=147.0,d=2.2,z=0.05,punch=False,flash=False)],
  [(["pov: you found a COZY co-op game","set in a magical forest"],0,None)], (B3,86.0), W, endcard=E)

# LB5 action: mit dem Blatt vom Baum springen
go("trollheim_lb5_leaf_jump", [
  dict(src=B3,a=123.0,d=0.8,flash=False),
  dict(src=B3,a=104.4,d=1.4,mark="story"), dict(src=B3,a=105.8,d=2.0,z=0.06), dict(src=B3,a=108.5,d=1.6),
  dict(src=B3,a=120.0,d=1.2,mark="R"), dict(src=B3,a=121.0,d=3.4,z=0.08,punch=False)],
  [(["who needs a parachute..."],"story","R"), (["...when you have a LEAF"],"R",None)], (B3,104.0), W, endcard=E)
