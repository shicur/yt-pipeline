from fs import make
segs=[dict(a=0.3,d=8.7,cx=560),dict(a=52.0,d=9.0,cx=600)]
texts=[(["pov: you're 3 inches tall","and found the perfect","camping spot"],0,5.4),
       (["you weren't the only one","who thought so 💀"],5.4,8.99),
       (["now he lives here.","guess we're roommates 😭"],9.0,18.0)]
make("trollheim_c4_roommates",segs,texts,"../v5/b70.mp4")
