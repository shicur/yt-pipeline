import sys, numpy as np, cv2
# Leichter Look: Kontrast/Glanz bleibt, nur leicht lila + dezentes Korn, 1080x1920
def look(src,dst,seed=1):
    im=cv2.imread(src)
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
    lab[...,0]=lab[...,0]*0.96
    lab[...,1]=128+(lab[...,1]-128)*0.9+1.5
    lab[...,2]=128+(lab[...,2]-128)*0.88-3
    x=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    rng=np.random.default_rng(seed); n=rng.normal(0,1,x.shape[:2]).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),0.6); n/=n.std()
    lum=cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    h,w=x.shape[:2]; tw=int(h*9/16)
    if w>tw: x=x[:,(w-tw)//2:(w-tw)//2+tw]; n=n[:,(w-tw)//2:(w-tw)//2+tw]; lum=lum[:,(w-tw)//2:(w-tw)//2+tw]
    x=cv2.resize(x,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    n=cv2.resize(n,(1080,1920)); lum=cv2.resize(lum,(1080,1920))
    x=np.clip(x+n[...,None]*4.5*(0.7+1.2*lum*(1-lum))[...,None],0,255)
    cv2.imwrite(dst,x.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
if __name__=="__main__":
    look(sys.argv[1],sys.argv[2])
