"""Mare, Tevere e Aniene nelle coordinate della Q (raggio del Raccordo = 100), dalla mappa delle acque della pagina 3D"""
import json,re,cv2,numpy as np
from PIL import Image
src=open('/home/claude/quartierinews/quartierinews.it/sorgente/dati/prep2.py').read()
X0,Y0,S=[eval(x) for x in __import__('sys').argv[1:4]]
g=json.load(open('/home/claude/marchio/geo.json')); C=g['c']; R=g['R']
a=np.array(Image.open('/home/claude/quartierinews/quartierinews.it/roma/acqua.webp').convert('L')); n=a.shape[0]
m=(a>118).astype(np.uint8)
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cs=sorted(cs,key=lambda c:-cv2.contourArea(c))
def qx(c): p=c[:,0,:].astype(float); return np.c_[((X0+p[:,0]/n*S)-C[0])/R*100,-((Y0+S-p[:,1]/n*S)-C[1])/R*100]
print([(round(cv2.contourArea(c)),len(c)) for c in cs[:6]])
from shapely.geometry import Polygon
def d(c,t):
    P=Polygon(qx(c)).simplify(t).exterior.coords; return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P[:-1])+'Z'
big=max(cs,key=lambda c:cv2.arcLength(c,True)); s=d(big,.35); print(len(s)); b=qx(big); print(b.min(0),b.max(0))
json.dump({'acqua':s},open('/home/claude/marchio/acque.json','w'))
