# motif pantai: cap pohon palem dan bunga kamboja
import numpy as np
hx=lambda c:np.array([int(c[j:j+2],16) for j in(1,3,5)])/255
def palem(S=192):
    from PIL import Image,ImageDraw
    Z=3;n=S*Z;im=Image.new('L',(n,n));d=ImageDraw.Draw(im);X=lambda x,y:((x+1)*n/2,(y+1)*n/2);c0=(.06,-.30)
    for i in range(15):t=i/14;x=c0[0]-.20*np.sin(t*1.5);y=c0[1]+t*1.22;w=.050+.035*t;d.polygon([X(x-w,y),X(x+w,y),X(x+w*.72,y+.075),X(x-w*.72,y+.075)],fill=255)
    for a,L,g in((-168,.80,.42),(-140,.78,.34),(-108,.64,.20),(-72,.64,.20),(-40,.78,.34),(-12,.80,.42),(168,.60,.55),(12,.60,.55)):
        a=np.radians(a);p=[(c0[0]+L*t*np.cos(a),c0[1]+L*t*np.sin(a)+g*t*t*1.5) for t in np.linspace(0,1,15)];d.line([X(*q) for q in p],fill=255,width=int(n*.022))
        for i in range(1,15):
            t=i/14;dx,dy=p[i][0]-p[i-1][0],p[i][1]-p[i-1][1];l=np.hypot(dx,dy);dx/=l;dy/=l;w=.21*np.sin(np.pi*min(1,t*.86+.12))**.8
            for q in(1,-1):e=(p[i][0]+dx*w*.62-dy*q*w*.75,p[i][1]+dy*w*.62+dx*q*w*.75+.03);d.polygon([X(p[i-1][0],p[i-1][1]),X(*p[i]),X(*e)],fill=255)
    return np.asarray(im.resize((S,S),Image.LANCZOS),float)/255
def bunga(S=128):
    y,x=np.mgrid[:S,:S]/(S/2.)-1;a=np.arctan2(y,x);r=np.hypot(x,y);p=np.abs(np.cos((a+np.pi/2)*2.5))**.55;m=(r<.50+.46*p-.0)*1.;m*=~((p<.30)&(r>.42));c=np.clip(1-r/.42,0,1);g=np.clip(1-np.abs(((a+np.pi/2)*2.5/np.pi+.5)%1-.5)*9,0,1)*(r>.25)*(r<.8);return m,c,g
def ikan(S=192):
    # ikan kecil khas game ini
    y,x=np.mgrid[:S,:S]/(S/2.)-1;m=((x+.12)/.62)**2+(y/.34)**2<1;m|=(x>.38)&(x<.9)&(np.abs(y)<(x-.34)*.85)&~((x>.74)&(np.abs(y)<(x-.74)*1.4));m|=(x>-.3)&(x<.25)&(y<-.2)&(y>-.52+.5*np.abs(x+.02));m&=~(np.hypot(x+.46,y+.07)<.06);m&=~((np.abs(np.hypot(x+.75,y)-.50)<.022)&(np.abs(y)<.26));return m*1.
IK=ikan();PL=palem();BG=bunga()
def cap(col,s,y,L,img,warna,o=1.):
    # L: daftar (s, y, ukuran, putar)
    S=img.shape[0]
    for cs,cy,z,r in L:
        u=(s-cs)/z;v=-(y-cy)/z;k=(np.abs(u)<1.4)&(np.abs(v)<1.4)
        if not k.any():continue
        U=u[k]*np.cos(r)-v[k]*np.sin(r);V=u[k]*np.sin(r)+v[k]*np.cos(r);i=np.clip(((V+1)*S/2),0,S-1).astype(int);j=np.clip(((U+1)*S/2),0,S-1).astype(int);a=img[i,j]*(np.abs(U)<.99)*(np.abs(V)<.99)*o;w=warna(i,j) if callable(warna) else warna;col[k]=col[k]*(1-a[:,None])+w*a[:,None]
def bungacap(col,s,y,L,putih,biru):
    m,c,g=BG
    def w(i,j):q=np.clip(c[i,j]*1.6,0,1)[:,None];d=(g[i,j]*.35)[:,None];return (putih*(1-d)+biru*d)*(1-q)+hx('#f6d36a')*q
    cap(col,s,y,L,m,w)
def sebar(r,s0,s1,y0,y1,d,z,rot=.5):
    # titik acak yang jaraknya terjaga
    P=[]
    for _ in range(4000):
        p=(r.uniform(s0,s1),r.uniform(y0,y1))
        if all(np.hypot(p[0]-q[0],p[1]-q[1])>d for q in P):P.append(p)
    return [(a,b,z*r.uniform(.85,1.15),r.uniform(-rot,rot)) for a,b in P]
def sarung(W=768,H=384):
    r=np.random.RandomState(8);y,x=np.mgrid[:H,:W].astype(float);s=x/H;v=1-y/H;C=np.zeros((H,W,3))+hx('#4fb3b5');n=np.sin(s*7+np.sin(v*6)*1.3)+np.sin(v*9-s*5+1);C=C*(1-.0)+(hx('#8ed8d2')-C)*np.clip(n*.8,0,1)[...,None]*.7;C=C+(hx('#2f8f9b')-C)*np.clip(-n*.8-.3,0,1)[...,None]*.7
    L=sebar(r,0,2,.04,.96,.27,.125,3);L+= [(a+2,b,z,q) for a,b,z,q in L if a<.2]+[(a-2,b,z,q) for a,b,z,q in L if a>1.8];bungacap(C,s,v,L,hx('#fff8f0'),hx('#f2a48f'));C[-6:]=hx('#ffe3c9');C[:26]=C[:26]*.86;return np.dstack([np.clip(C,0,1),np.ones((H,W))])

def kamboja(S=128):
    Z=3;y,x=np.mgrid[:S*Z,:S*Z]/(S*Z/2.)-1;C=np.zeros((S*Z,S*Z,3))+1;A=np.zeros((S*Z,S*Z))
    for i in range(5):
        a=i*2*np.pi/5-np.pi/2;u=x*np.cos(a)+y*np.sin(a);v=-x*np.sin(a)+y*np.cos(a);w=.34*np.sin(np.pi*np.clip(u/.97,0,1)**.8)**.75;k=(u>0)&(u<.97)&(np.abs(v-.03)<w);sh=np.clip(1-np.clip((v+w)/.10,0,1),0,1)*.20;yl=np.clip(1-u/.52,0,1)**1.1;c=np.stack([1-0*u,.99-.20*yl,.98-.75*yl],-1)*(1-sh)[...,None];C=np.where(k[...,None],c,C);A=np.maximum(A,k)
    return np.dstack([C,A]).reshape(S,Z,S,Z,4).mean((1,3))
