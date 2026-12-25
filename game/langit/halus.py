# awan jauh dilembutin, bintik dibuang, lalu dikompres
import sys,numpy as np;from PIL import Image;from scipy import ndimage as N
for k in sys.argv[1:]:
    O=np.load(f'/tmp/claude-0/s/133060213620/scratchpad/aw_{k}.npy')/255.;H=O.shape[0];assert O.shape[1]==4096
    v=1-(np.arange(H)+.5)/H;el=90*v**1.7;A=O[...,3];B=O[...,2]
    # makin dekat cakrawala, makin lebar penghalusnya
    P=np.dstack([O[...,:3]*A[...,None],A]);g=lambda s:np.dstack([N.gaussian_filter(P[...,c],s,mode=['nearest','wrap']) for c in range(4)]);p0,p1,p2=g((.8,.9)),g((1.6,2.2)),g((3.2,5.))
    t=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1));w1=(1-t(3.,8.,el))[:,None,None];w2=(1-t(1.2,3.6,el))[:,None,None];Q=p0*(1-w1)+p1*w1;Q=Q*(1-w2)+p2*w2
    a=Q[...,3];rgb=Q[...,:3]/np.maximum(a,1e-3)[...,None]
    if k not in('hujan','badai'):a=a*(.35+.65*t(.02,.26,rgb[...,2]))*t(.2,1.9,el)[:,None]
    f=np.dstack([N.gaussian_filter(rgb[...,c]*(a+1e-4),8,mode=['nearest','wrap'])/N.gaussian_filter(a+1e-4,8,mode=['nearest','wrap']) for c in range(3)]);m=np.clip(a*8,0,1)[...,None];rgb=rgb*m+f*(1-m)
    Image.fromarray((np.dstack([rgb,a])*255+.5).clip(0,255).astype(np.uint8),'RGBA').save(f'langit/{k}.webp',quality=58 if k=='senja' else 66,alpha_quality=92,method=5,exact=True)
