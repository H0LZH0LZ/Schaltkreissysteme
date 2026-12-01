# Stellt Schwarzweiß-Fotos frei: zusammenhängender heller Hintergrund vom Rand aus wird durchsichtig (weiche Kante)
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage
def frei(src,dst,thr=None):
    im=Image.open(src).convert('L');a=np.asarray(im).astype(np.float32)
    bg_level=np.median(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]))
    thr=thr or bg_level-28
    light=a>=thr
    lab,n=ndimage.label(light)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(edge))
    # kleine Löcher im Objekt nicht freistellen, Hintergrundmaske glätten
    bg=ndimage.binary_opening(bg,iterations=1)
    # helle Flächen im Objekt, die über schmale Lücken mit dem Rand verbunden sind, wieder schließen
    k=max(2,round(min(a.shape)/120))
    obj=ndimage.binary_closing(~bg,structure=np.ones((3,3)),iterations=k,border_value=0)
    obj=ndimage.binary_fill_holes(obj)
    # kleine lose Krümel entfernen
    lo,m=ndimage.label(obj)
    if m>1:
        sz=ndimage.sum(obj,lo,range(1,m+1));obj=np.isin(lo,1+np.flatnonzero(sz>=0.004*sz.max()))
    bg=~obj
    alpha=np.where(bg,0,255).astype(np.uint8)
    am=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.2))
    # Halo vermeiden: an der Kante Helligkeit Richtung Objekt ziehen
    out=Image.merge('LA',(im,am))
    out.save(dst,optimize=True)
    return float(bg.mean())
for s,d in zip(sys.argv[1::2],sys.argv[2::2]): print(d,round(frei(s,d),2))
