# Entrastert Fotos aus dem 1-Bit-Scan (Raster entfernen, 2x hochrechnen, nachschärfen)
import sys,cv2,numpy as np
def entrastern(c,sig=1.8,fx=2):
    c=c.astype(np.float32);b=cv2.GaussianBlur(c,(0,0),sig)
    b=cv2.resize(b,None,fx=fx,fy=fx,interpolation=cv2.INTER_LANCZOS4)
    bl=cv2.GaussianBlur(b,(0,0),2.0);sh=cv2.addWeighted(b,1.6,bl,-0.6,0)
    lo,hi=np.percentile(sh,1),np.percentile(sh,99.5)
    return np.clip((sh-lo)/(hi-lo)*255,0,255).astype(np.uint8)
if __name__=='__main__':
    seite,x,y,w,h,ziel=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
    pg=cv2.imread(seite,0);cv2.imwrite(ziel,entrastern(pg[y:y+h,x:x+w]))
