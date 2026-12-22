import sys, numpy as np, cv2
# Profil-Look: dunkler, gedämpft, lila-grau, Körnung (wie Profilbild/Banner)
def look(src,dst,crop_border=False,seed=1):
    im=cv2.imread(src)
    if crop_border:
        h,w=im.shape[:2]; m=int(min(h,w)*0.012); im=im[m:h-m,m:w-m]
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]; p5,p95=np.percentile(L,5),np.percentile(L,95)
    # v2 (22.12): sanfter, Glanz bleibt: p2/p98 -> L 26..150
    p2,p98=np.percentile(L,2),np.percentile(L,98)
    lab[...,0]=26+np.clip((L-p2)/max(p98-p2,1),0,1)*(150-26)
    lab[...,1]=128+(lab[...,1]-128)*0.88+2
    lab[...,2]=128+(lab[...,2]-128)*0.85-4
    x=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    rng=np.random.default_rng(seed); n=rng.normal(0,1,x.shape[:2]).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),0.6); n/=n.std()
    lum=cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    x=np.clip(x+n[...,None]*5*(0.7+1.2*lum*(1-lum))[...,None],0,255)
    # 9:16 sicherstellen
    h,w=x.shape[:2]; tw=int(h*9/16)
    if w>tw: x=x[:,(w-tw)//2:(w-tw)//2+tw]
    else:
        th=int(w*16/9); x=x[(h-th)//2:(h-th)//2+th] if h>th else x
    x=cv2.resize(x.astype(np.uint8),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(dst,x,[cv2.IMWRITE_JPEG_QUALITY,93])
if __name__=="__main__":
    for i,s in enumerate(sys.argv[1:]): look(s,f"slide_{i+1}.jpg",seed=i+1)
