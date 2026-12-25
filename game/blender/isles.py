# Denah pulau: satu sumber untuk Blender (bentuk tanah) dan game (jalan, laut, rumput). Jalankan sendiri untuk menulis isles.js
import math,json,numpy as np
PI=math.pi;A0=PI/2-.35;SHOPA=A0+.24;SC=[1.7,1.65,1.6,1.65]
wrap=lambda a:(a+PI)%(2*PI)-PI
gs=lambda a,c,w:np.exp(-(wrap(a-c)/w)**2)
def raw(i,a):
    b=wrap(a-A0)
    if i==0:r=27+2.2*np.cos(2*b+.3)-16.5*np.exp(-(wrap(b-PI+.25)/.46)**4)+3.2*gs(b,PI-.25-.8,.3)+3.6*gs(b,PI-.25+.8,.3)   # sabit dengan teluk
    if i==1:r=26.5+3.4*np.cos(2*b)+2.4*np.cos(3*b+1.2)+1.3*np.sin(5*b)-6.5*gs(b,-1.75,.24)   # lonjong, ada teluk sempit
    if i==2:r=27+1.9*np.cos(5*b+.4)+1.3*np.cos(8*b+2)+11.5*gs(b,2.45,.27)-3.2*gs(b,-2.2,.35)   # bergerigi dengan tanjung
    if i==3:t=np.abs(wrap(5*b))/PI;r=20.2+15.5*(1-t)**1.35   # bintang lima
    w=np.exp(-(wrap(b-.17)/([.42,.42,.42,.3][i]))**4);r0=[27,28,27,30][i]
    return (r*(1-w)+r0*w)*SC[i]
NH=12
def fourier(i):
    a=np.linspace(0,2*PI,2048,endpoint=False);r=raw(i,a);c=np.fft.rfft(r)/2048;return[[float(c[0].real),0]]+[[float(2*c[n].real),float(-2*c[n].imag)] for n in range(1,NH+1)]
SH=[fourier(i) for i in range(4)]
def Rad(i,a):
    a=np.asarray(a,float);return sum(c*np.cos(n*a)+s*np.sin(n*a) for n,(c,s) in enumerate(SH[i]))
def dRad(i,a):
    a=np.asarray(a,float);return sum(n*(s*np.cos(n*a)-c*np.sin(n*a)) for n,(c,s) in enumerate(SH[i]))
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def shore(i,x,z):
    a=np.arctan2(z,x);r=np.hypot(x,z);R=Rad(i,a);n=np.sqrt(1+(dRad(i,a)/R)**2);n=1+(n-1)*ss(.25,.7,r/R);return(R-r)/n
at=lambda i,off,d:(float(math.cos(A0+off)*(Rad(i,A0+off)-d)),float(math.sin(A0+off)*(Rad(i,A0+off)-d)))
# bukit: x,z,tinggi,lebar
HL=[[(*at(0,1.55,15),3.6,8.5),(*at(0,-1.9,14),3.0,8.5),(*at(0,.55,20),1.5,7)],[(*at(1,2.75,9),4.2,8.5),(*at(1,-1.35,14),2.4,8),(*at(1,.45,18),1.5,7)],[(*at(2,-1.2,9),3.6,7.5),(*at(2,.8,13),2.8,7),(*at(2,2.0,16),2.0,7)],[(*at(3,PI*.62,7),3.0,7.5),(*at(3,-PI*.6,10),2.6,7),(*at(3,PI*.2,12),1.6,6)]]
# kolam: x,z,jari-jari
POND=[[(*at(0,1.12,20),6.2)],[(*at(1,1.45,18),5.2),(*at(1,2.62,19),6.4)],[(*at(2,-.8,17),5.4)],[(*at(3,PI*.58,15),6.2)]]
# dermaga pancing tambahan (sudut)
DK=[[A0+1.45,A0-2.05],[A0+2.05,A0-1.1],[A0+1.05,A0-1.75],[A0+PI*.4,A0-PI*.8]]
# spot foto. s: tempat pemain berdiri, d/h/t: jarak, tinggi, dan titik pandang kamera, p: titik masuk, q: tanah diratakan, o: benda padat [kanan,depan,jari-jari]
FALL=lambda r:[[0,-r-2.2,2.9],[-4.2,-r-.6,2.1],[4.2,-r-.6,2.1],[-r-1.1,-2.6,1.2],[r+1.1,-2.6,1.2]]
def S_(n,k,i,off,d,out,s,cd,h,t,p,q,o):
    x,z=at(i,off,d);u=A0+off;g=1 if out else -1;return dict(n=n,k=k,x=x,z=z,f=math.atan2(g*math.cos(u),g*math.sin(u)),s=s,d=cd,h=h,t=t,p=p,q=q,o=o)
def PO(n,k,i,j,h=4.2,t=2.6):
    x,z,r=POND[i][j];return dict(n=n,k=k,x=x,z=z,f=math.atan2(-x,-z),s=r+1.1,d=r+10.5,h=h,t=t,p=r+1.7,q=r+4.2,o=FALL(r))
def spots():
    o=[]
    for i in range(4):
        # huruf besar nama pulau di pantai, menghadap laut
        off=[-.27,-.27,-.27,-.2][i];x,z=at(i,off,[5.6,5.6,5.6,9][i]);f=math.atan2(math.cos(A0+off),math.sin(A0+off));L=[dict(n='Huruf Pulau '+['Kelapa','Kabut','Kawah','Bintang'][i],k=f'huruf{i}',x=x,z=z,f=f,s=1.75,d=8.6,h=2.7)]
        if i==0:
            off=PI-.25+.8;x,z=at(0,off,5.2);u=A0+off;L.append(dict(n='Lingkar Bunga',k='foto0',x=x,z=z,f=math.atan2(-math.cos(u),-math.sin(u)),s=.25,d=7.4,h=2.3))
            L+=[S_('Mercusuar Karang','foto4',0,-1.42,8,0,3.0,15,3.2,4.4,3.7,4.2,[[0,0,2.5]]),S_('Ayunan Pantai','foto5',0,2.12,6.5,0,1.5,8,2.4,1.8,2.0,3.2,[[-1.75,0,.35],[1.75,0,.35],[0,0,.55]]),S_('Saung Bambu','foto6',0,-.86,10,1,2.7,9.6,2.8,1.9,3.1,3.6,[[0,0,1.75],[-1.35,.0,1.0],[1.35,0,1.0]]),PO('Laguna Kelapa','foto7',0,0)]
        if i==1:
            px,pz,pr=POND[1][0];f=math.atan2(-px,-pz);L.append(dict(n='Dek Danau',k='foto1',x=px,z=pz,f=f,s=.1,d=8.2,h=2.6))
            L+=[PO('Air Terjun Sunyi','foto8',1,1,4.4,3.2),S_('Lorong Lentera','foto9',1,-.72,15,1,3.2,9.5,2.5,2.0,5.0,5.6,[[g*1.5,v,.3] for g in(-1,1) for v in(-3.6,-1.2,1.2,3.6)]),S_('Pondok Teh','foto10',1,-2.45,10,0,3.0,10.5,3.0,2.2,3.4,4.0,[[0,0,2.1],[-1.6,0,1.1],[1.6,0,1.1]]),S_('Pohon Merah Muda','foto11',1,.78,14,0,2.0,11.5,3.0,2.9,2.7,3.6,[[0,-.5,1.0],[0,.75,.6]])]
        if i==2:
            off=2.45;x,z=at(2,off,6.0);u=A0+off;L.append(dict(n='Sarang Kawah',k='foto2',x=x,z=z,f=math.atan2(-math.cos(u),-math.sin(u)),s=.35,d=8.2,h=2.9))
            L+=[S_('Tebing Lahar','foto12',2,-1.95+4.98,13,0,4.6,12.5,3.6,2.7,5.0,5.2,[[0,-1.2,2.6],[-3.4,-.6,2.0],[3.4,-.6,2.0],[0,1.6,2.1]]),S_('Lorong Tulang','foto13',2,1.62,12,0,4.4,11,2.8,2.1,5.6,5.8,[[g*1.95,v,.3] for g in(-1,1) for v in(-4,-2.4,-.8,.8,2.4)]),S_('Kursi Obsidian','foto14',2,-2.62,9,0,2.2,8.6,2.4,2.1,2.7,3.6,[[0,-.35,1.35],[-1.9,-.3,.6],[1.9,-.3,.6]])]
            x,z,r=POND[2][0];L.append(dict(n='Kolam Air Panas',k='foto15',x=x,z=z,f=math.atan2(-x,-z),s=r+1.0,d=r+9.2,h=3.8,t=2.0,p=r+1.6,q=r+3.2,o=[[g*(r+.4)*math.sin(a),(r+.4)*math.cos(a),.8] for g in(-1,1) for a in(1.0,1.6,2.2,2.8)]))
        if i==3:
            off=PI*.8;x,z=at(3,off,8.0);u=A0+off;L.append(dict(n='Kursi Bulan',k='foto3',x=x,z=z,f=math.atan2(-math.cos(u),-math.sin(u)),s=1.6,d=8.4,h=2.4))
            L+=[PO('Air Terjun Cahaya','foto16',3,0,4.4,3.2),S_('Teropong Bintang','foto17',3,-PI*.4,11,0,2.9,11,2.9,2.4,3.4,4.2,[[0,0,2.3]]),S_('Gerbang Cahaya','foto18',3,PI*.4,13,0,1.0,10.5,2.7,2.5,2.4,4.0,[[-2.3,0,.6],[2.3,0,.6]]),S_('Taman Jamur','foto19',3,-PI*.8,12,0,2.2,9.4,2.7,2.0,2.7,4.0,[[0,.1,.75],[-2.2,-.6,.8],[2.3,-.5,.8],[.3,-2.2,1.0]])]
        o.append(L)
    return o
SP=spots()
YS=[1.35,1.35,1.35,1.35]
def hgt(i,x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);d=shore(i,x,z);h=np.where(d<0,np.maximum(-3.5,d*.42),np.where(d<3,d*.24,.72+.55*(1-np.exp(-(np.maximum(d,3)-3)*.5))));k=ss(3,9,d)
    h=h+k*(.13*np.sin(.33*x+i)*np.sin(.29*z-i)+.07*np.sin(.71*x-.4*z+i))
    for a,b,t,w in HL[i]:h=h+k*t*np.exp(-((x-a)**2+(z-b)**2)/(w*w))
    for q in SP[i]:
        if 'q' in q:w=1-ss(q['q'],q['q']+4,np.hypot(x-q['x'],z-q['z']));h=h+(YS[i]-h)*w*ss(.5,3,d)
    for a,b,r in POND[i]:h=-.85+(h+.85)*ss(r-1.9,r+.9,np.hypot(x-a,z-b))
    return h
# jalan setapak: titik-titik dari dermaga ke toko, tengah pulau, dan spot foto
def paths():
    o=[]
    for i in range(4):
        a=at(i,0,1.5);b=at(i,0,8);s=at(i,SHOPA-A0,1.6);c=[4.8,4.8,12.2,5.4][i];u=np.array(b)/np.hypot(*b)*c;L=[[a,b,tuple(u)],[b,at(i,.13,5.5),s]];G=[]
        for q in SP[i]:
            m=q.get('p',q['s']+.9)
            if q['k']=='foto1':m=6.0
            g=(q['x']+math.sin(q['f'])*m,q['z']+math.cos(q['f'])*m)
            if q['k'][0]=='h':L.append([b,((b[0]+g[0])/2,(b[1]+g[1])/2),g])
            else:
                ga=math.atan2(g[1],g[0]);w=.16 if len(G)%2 else -.16;r=np.hypot(*g);G.append((ga,g));L.append([(math.cos(ga)*c,math.sin(ga)*c)]+[(math.cos(ga+w*math.sin(t*PI))*(c+(r-c)*t),math.sin(ga+w*math.sin(t*PI))*(c+(r-c)*t)) for t in(.25,.5,.75)]+[g])
        L.append([(math.cos(q)*(c+.5),math.sin(q)*(c+.5)) for q in np.linspace(0,2*PI,13)])
        # jalan keliling: nyambung dari spot ke spot dan ke dermaga
        G.append((A0,b));G+=[(q,(math.cos(q)*float(Rad(i,q)-4),math.sin(q)*float(Rad(i,q)-4))) for q in DK[i]];G.sort(key=lambda q:wrap(q[0]-A0)%(2*PI))
        for k,(ga,g) in enumerate(G):
            gb,h=G[(k+1)%len(G)];dd=(gb-ga)%(2*PI);r0,r1=np.hypot(*g),np.hypot(*h);n=max(3,int(dd/.16));P=[g]
            for m in range(1,n):
                t=m/n;w=ga+dd*t;r=min(r0+(r1-r0)*t+1.6*math.sin(t*9+i),float(Rad(i,w))-6)
                for x,z,pr in POND[i]:
                    x0,z0=math.cos(w)*r,math.sin(w)*r;e=math.hypot(x0-x,z0-z)
                    if e<pr+2:r=max(c+1,math.hypot(x,z)-math.sqrt(max(0,(pr+2)**2-(math.hypot(x,z)*math.sin(w-math.atan2(z,x)))**2)))
                P.append((math.cos(w)*r,math.sin(w)*r))
            L.append(P+[h])
        for q in DK[i]:L.append([(math.cos(q)*float(Rad(i,q)-e),math.sin(q)*float(Rad(i,q)-e)) for e in(4,2.5,1)])
        def sm(P):
            P=np.array(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];R=[]
            for j in range(1,len(Q)-2):
                p,q,r,s=Q[j-1:j+3]
                for t in np.linspace(0,1,5)[:-1]:R.append(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3))
            return[[round(float(v),2) for v in p] for p in R+[P[-1]]]
        o.append([sm(p) for p in L])
    return o
PT=paths()
if __name__=='__main__':
    rd=lambda v:round(v,4) if isinstance(v,float) else [rd(q) for q in v] if isinstance(v,(list,tuple)) else {k:rd(q) for k,q in v.items()} if isinstance(v,dict) else v
    open('/home/user/mancing/isles.js','w').write('// dibuat oleh blender/isles.py, jangan diedit tangan\nconst GEO='+json.dumps(rd(dict(sh=SH,hl=HL,pond=POND,sp=SP,pt=PT,dk=DK)),separators=(',',':')).replace('"k"','k')+';\n')
    import sys
    if len(sys.argv)>1:
        n=420;g=np.linspace(-70,70,n);X,Z=np.meshgrid(g,g);im=[]
        for i in range(4):
            d=shore(i,X,Z);h=hgt(i,X,Z);c=np.zeros((n,n,3));c[...]=[40,110,170];c[d>-3]=[90,190,200];c[d>0]=[235,215,160];m=d>3.6;c[m]=np.stack([60+30*h,140+22*h,60+20*h],-1)[m];c[(h<0)&(d>3)]=[60,130,200]
            for p in PT[i]:
                for q in p:c[np.hypot(X-q[0],Z-q[1])<.7]=[150,110,70]
            for q in SP[i]:c[np.hypot(X-q['x'],Z-q['z'])<1.3]=[255,0,120]
            s=at(i,SHOPA-A0,4.3);c[np.hypot(X-s[0],Z-s[1])<1.9]=[255,60,0]
            for q in DK[i]:
                for e in np.linspace(-6,2,20):R_=float(Rad(i,q)-e);c[np.hypot(X-math.cos(q)*R_,Z-math.sin(q)*R_)<1.3]=[250,240,90]
            for q in SP[i]:
                for e in q.get('o',[]):cc,nn=math.cos(q['f']),math.sin(q['f']);c[np.hypot(X-q['x']-e[0]*cc-e[1]*nn,Z-q['z']+e[0]*nn-e[1]*cc)<e[2]]=[120,0,90]
            c[np.hypot(X,Z)<[4.8,4.8,11.4,5.1][i]]=[90,60,60]
            print(i,'R',Rad(i,np.linspace(-PI,PI,400)).min().round(1),Rad(i,np.linspace(-PI,PI,400)).max().round(1),'luas',int((d>0).sum()*(140/n)**2));im.append(c)
        c=np.concatenate(im,1).clip(0,255).astype(np.uint8);open(sys.argv[1],'wb').write(b'P6 %d %d 255\n'%(4*n,n)+c.tobytes())
