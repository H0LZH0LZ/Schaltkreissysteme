# Entrastert Fotos aus dem 1-Bit-Scan: Rasterpunkte glätten, doppelt auflösen, nachschärfen.
# Aufruf: python3 tools/entrastern.py seite.png x y b h ziel.png [--ki EDSR_x4.pb]
# --ki: Hochrechnen mit dem KI-Modell EDSR (opencv-contrib-python-headless<4.11; Modell:
#       https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb) und Entrauschen – schärfer.
import sys,cv2,numpy as np
def strecken(x):
    lo,hi=np.percentile(x,1),np.percentile(x,99.5);return np.clip((x-lo)/(hi-lo)*255,0,255).astype(np.uint8)
def entrastern(c,sig=1.8,fx=2):
    c=c.astype(np.float32);b=cv2.GaussianBlur(c,(0,0),sig)
    b=cv2.resize(b,None,fx=fx,fy=fx,interpolation=cv2.INTER_LANCZOS4)
    bl=cv2.GaussianBlur(b,(0,0),2.0);return strecken(cv2.addWeighted(b,1.6,bl,-0.6,0))
def entrastern_ki(c,modell,sig=1.3,f=0.6):
    h,w=c.shape;b=cv2.GaussianBlur(c.astype(np.float32),(0,0),sig)
    small=np.clip(cv2.resize(b,None,fx=f,fy=f,interpolation=cv2.INTER_AREA),0,255).astype(np.uint8)
    sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel(modell);sr.setModel('edsr',4)
    up=cv2.cvtColor(sr.upsample(cv2.cvtColor(small,cv2.COLOR_GRAY2BGR)),cv2.COLOR_BGR2GRAY)
    up=strecken(cv2.resize(up,(2*w,2*h),interpolation=cv2.INTER_AREA).astype(np.float32))
    d=cv2.fastNlMeansDenoising(up,None,h=9,templateWindowSize=7,searchWindowSize=21)
    return cv2.addWeighted(d,1.4,cv2.GaussianBlur(d,(0,0),1.2),-0.4,0)
if __name__=='__main__':
    a=sys.argv[1:];ki=None
    if '--ki' in a:i=a.index('--ki');ki=a[i+1];del a[i:i+2]
    seite,x,y,w,h,ziel=a[0],*map(int,a[1:5]),a[5]
    c=cv2.imread(seite,0)[y:y+h,x:x+w]
    cv2.imwrite(ziel,entrastern_ki(c,ki) if ki else entrastern(c))
