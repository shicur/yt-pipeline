import sys; sys.path.insert(0,'.')
from clip_text import make
W="../weeknd/src/"
G="eq=gamma=1.15:saturation=1.15:contrast=1.06"
segsA=[dict(src=W+"gta_v_alt.mp4",a=22.3,d=0.93,vert=True,flash=False,z=0.05),
  dict(src=W+"gta_v.mp4",a=0.3,d=1.0,vert=True,mark="story"), dict(src=W+"gta_v_alt.mp4",a=4.0,d=1.0,vert=True),
  dict(src=W+"gta_v_alt.mp4",a=6.0,d=1.0,vert=True), dict(src=W+"gta_v.mp4",a=14.6,d=1.0,vert=True),
  dict(src=W+"gta_v_alt.mp4",a=8.2,d=1.0,vert=True), dict(src=W+"gta_v.mp4",a=18.2,d=1.0,vert=True),
  dict(src=W+"gta_v_alt.mp4",a=22.0,d=1.0,vert=True,mark="R",z=0.04), dict(src=W+"gta_v.mp4",a=25.8,d=2.0,vert=True,z=0.08),
  dict(src=W+"gta_v.mp4",a=28.0,d=2.0,vert=True,z=0.04)]
make("weeknd_A_final_chapter", segsA,
  [(["POV: you finally reach the","FINAL chapter of GTA 6..."],"story","R"), (["...and THIS song","starts playing"],"R",None)],
  (W+"gta_v.mp4",0), G)
b=1.254
segsB=[dict(src=W+"perf_v2.mp4",a=36.0,d=b/2,vert=True,flash=False),
  dict(src=W+"perf_v2.mp4",a=0.0,d=b,vert=True,mark="story",z=0.06), dict(src=W+"perf_app.mp4",a=128.0,d=b),
  dict(src=W+"perf_v.mp4",a=2.0,d=b,vert=True), dict(src=W+"perf_v2.mp4",a=15.0,d=b,vert=True,z=0.05),
  dict(src=W+"perf_app.mp4",a=112.0,d=b), dict(src=W+"perf_v.mp4",a=13.4,d=b,vert=True),
  dict(src=W+"perf_v2.mp4",a=33.0,d=b,vert=True,mark="R"), dict(src=W+"perf_v.mp4",a=22.0,d=2*b,vert=True,z=0.08),
  dict(src=W+"perf_v2.mp4",a=36.0,d=2*b,vert=True,z=0.05)]
make("weeknd_B_premiere", segsB,
  [(["nobody was ready for","THIS at The Game Awards..."],"story","R"), (["...The Weeknd performing","his GTA 6 song LIVE"],"R",None)],
  (W+"perf_v2.mp4",0), G)
