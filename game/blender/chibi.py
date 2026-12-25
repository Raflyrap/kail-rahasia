# badan dipendekkan dan ditebalkan: kaki tangan gemuk, badan mungil
import numpy as np
from manusia import BF,NB,ID,smooth,normals
def garis(P,A):
    # titik terdekat di garis patah A
    best=None;bd=np.full(len(P),9.)
    best=np.zeros_like(P)
    for a,b in zip(A[:-1],A[1:]):
        d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);q=a+t[:,None]*d;e=np.linalg.norm(P-q,axis=1);m=e<bd;best[m]=q[m];bd[m]=e[m]
    return best
def chibi(b,g):
    P=b.P.copy();W=b.W;B=b.B;h=B['hips'][1]-.06;ly,ty=(.74,.90) if g=='m' else (.77,.88);sx=1.06 if g=='m' else 1.10
    lx=B['thR'][0];geser=.052 if g=='m' else .045
    def peta(Q,leg=0.):
        Q=np.array(Q,float);y=Q[...,1].copy();Q[...,1]=np.where(y<h,y*ly,h*ly+(y-h)*ty);Q[...,0]=Q[...,0]*sx+np.sign(Q[...,0])*geser*leg;Q[...,2]*=1.04;return Q
    legw=W[:,[ID[q] for q in('thR','shR','ftR','thL','shL','ftL')]].sum(1)*smooth(.0,.06,np.abs(P[:,0]))
    P=peta(P,legw);
    for d in(b.J,):
        for k in list(d):l=1. if any(k.startswith(q) for q in('upperleg','lowerleg','foot','toe')) else 0.;d[k]=tuple(peta(v,l) for v in d[k])
    for k in B:B[k]=peta(B[k],1. if k[:2] in('th','sh','ft') else 0.)
    # licinkan otot, kecuali tangan, kaki bawah, kepala
    A=BF[(BF<NB).all(1)];E=np.concatenate([A[:,[i,(i+1)%4]] for i in range(4)]);n=np.zeros(NB);np.add.at(n,E.ravel(),1)
    m=1-np.clip(W[:NB][:,[ID[q] for q in('haR','haL','ftR','ftL','head','eyes','lash','brow','mouth')]].sum(1)*1.5,0,1)
    for _ in range(48):s=np.zeros((NB,3));np.add.at(s,E[:,0],P[E[:,1]]);np.add.at(s,E[:,1],P[E[:,0]]);P[:NB]+=(s/np.maximum(n,1)[:,None]-P[:NB])*(m*.5)[:,None]
    # dada dibuat datar halus
    md=smooth(B['spine'][1],B['spine'][1]+.08,P[:NB,1])*m*(1-np.clip(W[:NB][:,[ID[q] for q in('uaR','uaL','faR','faL')]].sum(1)*1.4,0,1))*smooth(-.02,.04,P[:NB,2])
    for _ in range(150 if g=='f' else 60):s=np.zeros((NB,3));np.add.at(s,E[:,0],P[E[:,1]]);np.add.at(s,E[:,1],P[E[:,0]]);P[:NB]+=(s/np.maximum(n,1)[:,None]-P[:NB])*(md*.5)[:,None]
    for sd in 'RL':
        a=[B['ua'+sd],B['fa'+sd],B['ha'+sd],B['ha'+sd]+(B['ha'+sd]-B['fa'+sd])*.8];w=W[:,ID['ua'+sd]]+W[:,ID['fa'+sd]]+W[:,ID['ha'+sd]];q=garis(P,a);k=1+(.55*smooth(.35,1,W[:,ID['ua'+sd]])*1+.80*W[:,ID['fa'+sd]]+.22*W[:,ID['ha'+sd]]);P=P+(P-q)*((k-1)*smooth(.2,.9,w))[:,None]
        l=[B['th'+sd]+[0,.1,0],B['sh'+sd],B['ft'+sd],B['ft'+sd]*[1,0,1]];w=W[:,ID['th'+sd]]+W[:,ID['sh'+sd]]+W[:,ID['ft'+sd]];q=garis(P,l);ks=.42*W[:,ID['th'+sd]]+1.0*W[:,ID['sh'+sd]];d=(P-q)*(ks*smooth(.2,.95,w))[:,None];d[:,1]*=.3;P=P+d
        f=smooth(.3,1,W[:,ID['ft'+sd]]);c=B['ft'+sd];P[:,0]+=(P[:,0]-c[0])*.42*f;P[:,2]+=(P[:,2]-c[2])*.12*f
    # dua kaki nggak saling tembus
    lw=smooth(.4,1,legw);P[:,0]=np.where(np.abs(P[:,0])<9,np.sign(np.where(W[:,[ID['thR'],ID['shR'],ID['ftR']]].sum(1)>=W[:,[ID['thL'],ID['shL'],ID['ftL']]].sum(1),1,-1))*np.maximum(np.abs(P[:,0]),.008)*lw+P[:,0]*(1-lw),P[:,0])
    P[:,1]-=P[:NB,1].min();b.Pl=b.P[:NB].copy();b.P=P;b.Nb=normals(P[:NB],A)
