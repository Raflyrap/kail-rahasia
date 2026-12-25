# ubah badan dasar jadi gaya anime: mata besar, hidung dan mulut kecil, dagu lancip, kulit halus
import numpy as np
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def target(g):
    L=[('nose/nose-width3-decr',.8),('nose/nose-width2-decr',.5),('nose/nose-point-width-decr',.8),('nose/nose-flaring-decr',.6),('nose/nose-scale-vert-decr',.6),('nose/nose-hump-decr',.4),('nose/nose-point-up',.35),('nose/nose-nostrils-width-decr',.8),
       ('mouth/mouth-scale-horiz-decr',1.),('mouth/mouth-upperlip-height-decr',.6),('mouth/mouth-lowerlip-height-decr',.4),('mouth/mouth-laugh-lines-out',.5),('mouth/mouth-upperlip-volume-decr',.3),
       ('chin/chin-width-decr',.7 if g=='f' else .4),('chin/chin-height-decr',.5 if g=='f' else .15),('chin/chin-triangle',.45),('chin/chin-bones-decr',.5),('head/head-invertedtriangular',.35),('head/head-oval',.3),('head/head-fat-decr',.15)]
    for s in 'lr':L+=[(f'cheek/{s}-cheek-bones-decr',.7),(f'eyes/{s}-eye-bag-decr',.8),(f'eyes/{s}-eye-height2-incr',.6),(f'eyes/{s}-eye-height1-incr',.4),(f'eyes/{s}-eye-height3-incr',.3),(f'eyes/{s}-eye-corner2-up',.25)]
    return L
def bentuk(V,g,NB,F,eL,eR):
    V=V.copy();e=np.abs(eL+eR)*0+(eL+eR)/2;ex=abs(eL[0]);r=ex*.62;ey=e[1];ez=e[2];f=ss(ez-ex*2.6,ez-ex*.4,V[:,2]);X=np.abs(V[:,0]);sg=np.sign(V[:,0])
    # hidung: lebih kecil dan rendah
    nt=[i for i in range(NB) if X[i]<ex*.05 and ey-ex*2.2<V[i,1]<ey-ex*.5];t=V[nt][np.argmax(V[nt][:,2])]
    d=np.sqrt((V[:,0]/(ex*1.05))**2+((V[:,1]-t[1]-ex*.18)/(ex*1.25))**2);w=(1-ss(.35,1.15,d))*f;z0=t[2]-ex*.62
    V[:,2]=np.where(V[:,2]>z0,z0+(V[:,2]-z0)*(1-.42*w),V[:,2]);V[:,0]*=1-.34*w;V[:,1]+=(t[1]+ex*.1-V[:,1])*.2*w
    # mata: area sekitar mata dibesarkan
    sx,sy=(1.42,1.82) if g=='f' else (1.34,1.5);X=np.abs(V[:,0]);dx=X-ex;dy=V[:,1]-ey;d=np.hypot(dx/r,dy/r);w=(1-ss(.95,2.75,d))*f;k=ss(0,ex*.55,X)
    X=X+w*k*(dx*(sx-1)+ex*.12);V[:,1]+=w*(dy*(sy-1)-ex*.1);V[:,0]=sg*X
    # haluskan pipi, dahi, dan hidung
    A=F[(F<NB).all(1)];n=np.zeros(NB);E=np.concatenate([A[:,[i,(i+1)%4]] for i in range(4)]);X=np.abs(V[:NB,0]);dm=np.hypot(X/(ex*1.0),(V[:NB,1]-(t[1]-ex*.72))/(ex*.5))
    de=np.hypot((X-ex*1.1)/(r*sx*1.25),(V[:NB,1]-ey)/(r*sy*1.2));m=ss(1.,1.5,de)*ss(1.,1.6,dm)*f[:NB]*ss(ey-ex*4.4,ey-ex*3.4,V[:NB,1])*(1-ss(ex*2.,ex*2.3,X));np.add.at(n,E.ravel(),1)
    for _ in range(14):
        s=np.zeros((NB,3));np.add.at(s,E[:,0],V[E[:,1]]);np.add.at(s,E[:,1],V[E[:,0]]);q=s/np.maximum(n,1)[:,None];V[:NB]+=(q-V[:NB])*(m*.5)[:,None]
    return V
def mata(i,S=256):
    # iris gambar tangan: gradasi gelap ke terang, garis tepi, kilau putih
    C=[('#3a1a10','#a8623a'),('#120c14','#5a4a5c'),('#0f3a22','#4fb06a'),('#12295e','#58a8ee'),('#331660','#a873ee')][i];h=lambda c:np.array([int(c[j:j+2],16) for j in(1,3,5)])/255
    y,x=np.mgrid[:S*3,:S*3]/(S*3.);a=np.zeros((S*3,S*3,3))+.97;a*=np.array([1,.985,.98])
    for cx,cy in((.708,.296),(.294,.702)):
        u=(x-cx)/.150;v=(y-cy)/.150;d=np.hypot(u,v);aa=lambda r,w=.03:np.clip((r-d)/w+.5,0,1)[...,None];D,L=h(C[0]),h(C[1])
        sh=np.clip(1-np.exp(-((v+1.25)/.5)**2)*.35*(np.abs(u)<1.9)*(np.abs(v)<1.8),0,1)[...,None];a=a*sh
        t=np.clip((v+.55)/1.4,0,1)[...,None]**1.15;ir=D*(1-t)+L*t;an=np.arctan2(v,u);ir=ir*(1+.10*np.sin(an*34)*np.clip((d-.35)/.4,0,1))[...,None]
        ir=ir*(1-.62*np.clip((d-.8)/.2,0,1)[...,None]);a=a*(1-aa(1.))+ir*aa(1.);pu=np.hypot(u/.40,(v+.02)/.46);p=np.clip((1-pu)/.08+.5,0,1)[...,None];a=a*(1-p)+D*.22*p
        for ux,vy,rx,ry,o in((-.36,-.42,.27,.23,1.),(.40,.46,.13,.12,.85)):q=np.hypot((u-ux)/rx,(v-vy)/ry);p=np.clip((1-q)/.12+.5,0,1)[...,None]*o;a=a*(1-p)+p
        g_=np.exp(-((u/.62)**2+((v-.62)/.26)**2))[...,None]*(d<.86)[...,None]*.45;a=a*(1-g_)+np.minimum(L*1.35,1)*g_
    a=a.reshape(S,3,S,3,3).mean((1,3));return np.dstack([np.clip(a,0,1),np.ones((S,S))])
