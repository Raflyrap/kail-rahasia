# Karakter manusia realistis: bentuk dan tekstur dari aset MakeHuman (CC0), dipas ke kerangka gerak game. Jalankan: python3 manusia.py
import numpy as np,json,os,pickle,io,re,sys,glob
from PIL import Image,ImageFilter
from scipy.ndimage import distance_transform_edt
from scipy.spatial.transform import Rotation as Ro
T='/tmp/claude-0/s/133060213620/scratchpad';A=T+'/mh/deb/usr/share/makehuman/data/';Gt=T+'/mh/mh.git_/makehuman/data/';PI=np.pi
B=np.load(A+'3dobjs/base.npz');BV=B['coord'].astype(float);BF=B['fvert'].astype(int);BT=B['texco'].astype(float);BU=B['fuvs'].astype(int);NB=13380
SEG=[l.split()[1] for l in open(Gt+'3dobjs/base.obj') if l.startswith('g ')]
def tg(n):
    d=np.zeros_like(BV)
    for l in open(Gt+'targets/'+n+'.target'):
        if l[0] in '#\n':continue
        i,x,y,z=l.split();d[int(i)]=[float(x),float(y),float(z)]
    return d
W0=json.load(open(Gt+'rigs/default_weights.mhw'))['weights'];SK=json.load(open(Gt+'rigs/default.mhskel'));JT=SK['joints']
# ---------- kerangka game. +x = sisi R di game
NM=['hips','spine','chest','head','uaR','faR','haR','uaL','faL','haL','thR','shR','ftR','thL','shL','ftL','pack','eyes','lash','brow','mouth'];ID={n:i for i,n in enumerate(NM)};PR=[-1,0,1,2,2,4,5,2,7,8,0,10,11,0,13,14,2,3,3,3,3]
def bone(n):
    s='R' if n.endswith('.L') else 'L';b=re.sub(r'\.[LR]$','',n)
    if b in('root','pelvis','spine05'):return 'hips'
    if b in('spine04','spine03'):return 'spine'
    if b in('spine02','spine01','breast','clavicle'):return 'chest'
    if b=='shoulder01':return ('chest','ua'+s)
    if b=='neck01':return ('chest','head')
    if b.startswith('upperarm'):return 'ua'+s
    if b.startswith('lowerarm'):return 'fa'+s
    if b.startswith(('wrist','metacarpal','finger')):return 'ha'+s
    if b.startswith('upperleg'):return 'th'+s
    if b.startswith('lowerleg'):return 'sh'+s
    if b.startswith(('foot','toe')):return 'ft'+s
    if b in('jaw','special04','oris01','oris02','oris06','oris07') or b.startswith('tongue'):return 'mouth'
    return 'head'
def weights():
    W=np.zeros((len(BV),21))
    for n,L in W0.items():
        t=bone(n);L=np.array(L);v=L[:,0].astype(int)
        for q in((t,) if isinstance(t,str) else t):W[v,ID[q]]+=L[:,1]*(1 if isinstance(t,str) else .5)
    s=W.sum(1,keepdims=True);W/=np.where(s>0,s,1);W[s[:,0]==0,0]=1;return W
def jpos(V,b,e):k=f'{b}____{e}';return V[JT[k]].mean(0)
def smooth(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
class Body:
    def __init__(s,g):
        s.g=g;G={'m':'male','f':'female'}[g];V=BV.copy()
        for n,w in [(f'macrodetails/asian-{G}-young',.8),(f'macrodetails/caucasian-{G}-young',.2),(f'macrodetails/universal-{G}-young-averagemuscle-averageweight',.26),(f'macrodetails/universal-{G}-young-maxmuscle-averageweight',.04),(f'macrodetails/universal-{G}-young-averagemuscle-minweight',.7),(f'macrodetails/proportions/{G}-young-averagemuscle-averageweight-idealproportions',1.)]:
            if w:V+=tg(n)*w
        # ramping dan kaki lebih jenjang
        hp=jpos(V,'upperleg01.L','head')[1];V=V.copy();V[:,0]*=.885 if g=='m' else .92;V[:,2]*=.95;V[:,1]=np.where(V[:,1]<hp,hp+(V[:,1]-hp)*1.09,V[:,1])
        s.V0=V;s.W=weights();s.names=list(W0);s.pose()
    def pose(s):
        V=s.V0;H=2.5 if s.g=='m' else 2.36;lo=V[:NB,1].min();k=H/(V[:NB,1].max()-lo);s.k=k;Q=(V-[0,lo,0])*k
        J={n:(jpos(Q,n,'head'),jpos(Q,n,'tail')) for n in SK['bones']}
        # lengan diturunkan, jari digenggam santai: skinning penuh pakai bobot asli
        M={};wl={}
        def set_(n,R,p):M[n]=(R,p)
        for sd,g in(('.L',1),('.R',-1)):
            a=J['upperarm01'+sd][0];e=J['lowerarm01'+sd][0];w=J['wrist'+sd][0]
            def al(d,t):d=d/np.linalg.norm(d);t=np.array(t,float);t/=np.linalg.norm(t);return Ro.align_vectors([t],[d])[0].as_matrix() if 0 else rot2(d,t)
            Rc=Ro.from_euler('z',-g*9,degrees=True).as_matrix();c0=J['clavicle'+sd][0];fc=lambda p:Rc@(p-c0)+c0
            a1=fc(a);Ru=al(e-a,(g*.115,-1,-.02));e1=a1+Ru@(e-a);Rf=al(w-e,(g*.055,-1,.13));tw=Ro.from_rotvec(np.array([g*.055,-1,.13])/1.01*np.radians(-g*8)).as_matrix();Rf=tw@Rf;w1=e1+Rf@(w-e)
            for n in SK['bones']:
                if not n.endswith(sd):continue
                b=n[:-2]
                if b in('clavicle','shoulder01'):M[n]=(Rc,c0-Rc@c0)
                elif b.startswith('upperarm'):M[n]=(Ru,a1-Ru@a)
                elif b.startswith('lowerarm'):M[n]=(Rf,e1-Rf@e)
                elif b=='wrist' or b.startswith('metacarpal'):M[n]=(Rf,e1-Rf@e)
            # jari: tiap ruas menekuk ke arah telapak
            pal=J['metacarpal2'+sd][1]-J['wrist'+sd][0];sid=J['finger2-1'+sd][0]-J['finger5-1'+sd][0];ax=sid/np.linalg.norm(sid);nrm=np.cross(pal,ax)*g;
            for f in range(1,6):
                R0,p0=M['wrist'+sd]
                for j in range(1,4):
                    n=f'finger{f}-{j}{sd}'
                    if n not in J:continue
                    h=J[n][0]
                    if f==1:axx=np.cross(J[n][1]-h,J['finger3-1'+sd][0]-h);an=[14,22,26][j-1]
                    else:axx=np.cross(J[n][1]-h,nrm);an=[38,46,30][j-1]
                    axx=axx/np.linalg.norm(axx);r=Ro.from_rotvec(axx*np.radians(an)).as_matrix();h1=R0@h+p0;R1=R0@r;p1=h1-R1@h;M[n]=(R1,p1);R0,p0=R1,p1
            # kaki dirapatkan, telapak tetap rata
            h=J['upperleg01'+sd][0];Rl=Ro.from_euler('z',-g*6.6,degrees=True).as_matrix();f0=J['foot'+sd][0];f1=Rl@(f0-h)+h
            for b in('upperleg01','upperleg02','lowerleg01','lowerleg02'):M[b+sd]=(Rl,h-Rl@h)
            for n in SK['bones']:
                if n.endswith(sd) and n.startswith(('foot','toe')):M[n]=(np.eye(3),f1-f0)
        s.M=M;s.lo=lo;s.Wf=np.zeros((len(Q),len(s.names)))
        for i,n in enumerate(s.names):L=np.array(W0[n]);s.Wf[L[:,0].astype(int),i]=L[:,1]
        s.hd=None;P=s.deform(V,s.Wf);Jp={}
        for n in J:
            R,p=M.get(n,(np.eye(3),np.zeros(3)));Jp[n]=(R@J[n][0]+p,R@J[n][1]+p)
        # kepala dibesarin dikit biar mukanya kebaca di layar HP
        s.hi=[k for k,n in enumerate(s.names) if ID['head']==ID.get(bone(n)) or bone(n)=='mouth'];hd=Jp['neck03'][0];z=1.2 if s.g=='m' else 1.22;s.hd=hd;s.z=z;P=s.deform(V,s.Wf)
        for n in('head','jaw','eye.L','eye.R'):Jp[n]=tuple(hd+(q-hd)*z for q in Jp[n])
        s.dy=0;s.dy=P[:NB,1].min();P=s.deform(V,s.Wf);s.P=P;Jp={n:tuple(q-[0,s.dy,0] for q in v) for n,v in Jp.items()};s.J=Jp;j=lambda n,e=0:Jp[n][e]
        c=lambda p:np.array([0,p[1],p[2]]);ey=(j('eye.L')+j('eye.R'))/2;B_={'hips':c((j('upperleg01.L')+j('upperleg01.R'))/2)+[0,.06,0],'spine':c(j('spine04')),'chest':c(j('spine02')),'head':c(j('neck02'))}
        for a,g in(('.L','R'),('.R','L')):B_.update({'ua'+g:j('upperarm01'+a),'fa'+g:j('lowerarm01'+a),'ha'+g:j('wrist'+a),'th'+g:j('upperleg01'+a),'sh'+g:j('lowerleg01'+a),'ft'+g:j('foot'+a)})
        B_['pack']=B_['chest']+[0,.25,-.16];B_['eyes']=ey;B_['lash']=ey;B_['brow']=ey+[0,.06,.04];B_['mouth']=c(j('jaw'));s.B={k:v.copy() for k,v in B_.items()}
        # kelopak atas ikut tulang kedip
        up=np.zeros(len(P))
        for n in('orbicularis03.L','orbicularis03.R'):
            L=np.array(W0[n]);up[L[:,0].astype(int)]=np.maximum(up[L[:,0].astype(int)],L[:,1])
        s.up=up
    def deform(s,V,W):
        Q=(V-[0,s.lo,0])*s.k;t=W.sum(1);X=W/np.where(t>1e-6,t,1)[:,None];P=Q*(t<=1e-6)[:,None]
        for i,n in enumerate(s.names):
            w=X[:,i:i+1]
            if w.any():R,p=s.M.get(n,(np.eye(3),np.zeros(3)));P=P+(Q@R.T+p)*w
        if s.hd is not None:kh=smooth(0,1,X[:,s.hi].sum(1))[:,None]*(s.z-1)+1;P=s.hd+(P-s.hd)*np.where(P[:,1:2]>s.hd[1]-.14,kh,1);P[:,1]-=getattr(s,'dy',0)
        return P
def rot2(a,b):
    v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def normals(P,F):
    n=np.zeros_like(P);a=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]])
    for i in range(4):np.add.at(n,F[:,i],a)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
# ---------- baju dan rambut: tiap titik nempel di tiga titik badan
class Clo:
    def __init__(s,d,name=None):
        f=glob.glob(A+d+'/*.mhclo') if name is None else [A+d+'/'+name+'.mhclo'];L=open(f[0]).read().split('\n');z=np.load(f[0][:-5]+'npz');s.F=z['fvert'].astype(int);s.U=z['texco'].astype(float);s.FU=z['fuvs'].astype(int);s.sc=[None]*3;s.dl=np.zeros(len(BV),bool);R=[];m=0
        for l in L:
            t=l.split()
            if not t or l[0]=='#':continue
            if t[0] in('x_scale','y_scale','z_scale'):s.sc['xyz'.index(t[0][0])]=(int(t[1]),int(t[2]),float(t[3]));continue
            if t[0]=='verts':m=1;continue
            if t[0] in('material','vertexboneweights_file','tag'):continue
            if t[0]=='delete_verts':m=2;continue
            if m==1 and re.match(r'^[\d-]',t[0]):R.append([int(t[0])]*3+[1,0,0,0,0,0] if len(t)==1 else [int(q) for q in t[:3]]+[float(q) for q in t[3:9]])
            elif m==1:m=0
            elif m==2:
                q=' '.join(t).replace(' - ','-').split()
                for r in q:
                    if '-' in r:a,b=r.split('-');s.dl[int(a):int(b)+1]=1
                    else:s.dl[int(r)]=1
        R=np.array(R);s.ix=R[:,:3].astype(int);s.w=R[:,3:6];s.d=R[:,6:9];assert len(R)==len(z['coord']),(len(R),z['coord'].shape)
        for f in glob.glob(os.path.dirname(f[0])+'/*.mhmat')[:1]:s.tex=os.path.dirname(f)+'/'+re.search(r'diffuseTexture (\S+)',open(f).read())[1]
    def fit(s,b,V=None):
        # dipasang di pose asli, lalu dibawa ke pose turun lewat gerak lokal titik badan
        V0=b.V0 if V is None else V;k=[abs(V0[x[0]][i]-V0[x[1]][i])/x[2] if x else 1 for i,x in enumerate(s.sc)]
        P0=(V0[s.ix]*s.w[:,:,None]).sum(1)+s.d*np.array(k);W=np.clip((b.Wf[s.ix]*s.w[:,:,None]).sum(1),0,None);q=b.deform(P0,W)
        if V is not None or not hasattr(b,'Pl'):return q
        # ikut perubahan bentuk badan: tiap titik kain digeser bareng kulit terdekatnya
        from scipy.spatial import cKDTree
        w=s.W(b);w3=lambda w:np.c_[w[:,[4,5,6,10,11,12]].sum(1)-w[:,[7,8,9,13,14,15]].sum(1),w[:,4:10].sum(1),w[:,10:16].sum(1)]*.25
        d,i=cKDTree(np.c_[b.Pl,w3(b.W[:NB])]).query(np.c_[q,w3(w)],k=10);d=1/(d+.012)**2;d/=d.sum(1,keepdims=True);q=q+((b.P[:NB]-b.Pl)[i]*d[:,:,None]).sum(1)
        tr=cKDTree(b.P[:NB])
        for _ in range(3):_,i=tr.query(q);h=((q-b.P[i])*b.Nb[i]).sum(1);q=q+b.Nb[i]*np.clip(.010-h,0,.03)[:,None]
        return q
    def W(s,b):w=np.clip((b.W[s.ix]*s.w[:,:,None]).sum(1),0,None);return w/w.sum(1,keepdims=True)

def rgb(c):return np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
# ---------- atlas tekstur
TL={}
def tile(n,im,w,h):
    a=np.asarray(im.convert('RGBA'),float)/255;TL[n]=[a,w,h]
def bleed(a):
    # warna di balik bagian tembus pandang diisi warna tetangga, biar tepinya nggak putih
    m=a[...,3]<.35
    if m.any() and not m.all():_,ix=distance_transform_edt(m,return_indices=True);a=a.copy();a[...,:3]=a[...,:3][ix[0],ix[1]]
    return a
def rz(a,w,h):
    pm=Image.fromarray((np.clip(a[...,:3],0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS);al=Image.fromarray((np.clip(a[...,3],0,1)*255).astype(np.uint8)).resize((w,h),Image.BOX);return np.dstack([np.asarray(pm),np.asarray(al)])
def pack(W=2048):
    L=sorted(TL.items(),key=lambda q:-q[1][2]);x=y=sh=0;R={};pd=6;cf=T+'/atlas.cache';K=pickle.load(open(cf,'rb')) if os.path.exists(cf) else {}
    for n,(a,w,h) in L:
        if x+w+2*pd>W:x=0;y+=sh;sh=0
        R[n]=(x+pd,y+pd,w,h);x+=w+2*pd;sh=max(sh,h+2*pd)
    H=(y+sh+63)//64*64;O=np.zeros((H,W,4),np.uint8);G_={}
    for n,(a,w,h) in L:
        x,y,_,_=R[n];s=VER.get(n,0);z=K[n][1] if n in K and K[n][0]==(w,h,s) else rz(bleed(a()),w,h);G_[n]=((w,h,s),z);O[y-pd:y+h+pd,x-pd:x+w+pd]=np.pad(z,((pd,pd),(pd,pd),(0,0)),'edge')
    pickle.dump(G_,open(cf,'wb'));return O,R
VER=dict(kaos=3,**{f'alis{i}':5 for i in range(5)},kulitm=6,kulitf=6,mukaan=2,mulut=1,buka=1,**{f'mata{i}{g}':5 for i in range(5) for g in 'mf'},sarung=2,kamboja=1,sepatu4=2,helai=22,cepak=21)
def im(f):return Image.open(f)
FC=(.633,.165,1.0,.875)   # potongan muka di tekstur kulit
def pulauUV():
    global _pu
    if '_pu' not in globals():
        from PIL import ImageDraw
        m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m)
        for q in BU[(BF<NB).all(1)]:d.polygon([tuple(v) for v in BT[q]*[2048,-2048]+[0,2048]],fill=255)
        _pu=distance_transform_edt(np.asarray(m.filter(ImageFilter.MinFilter(9)))==0,return_distances=False,return_indices=True)
    return _pu
KD=np.array([.92,.885,.875])
def kulit(g,face):
    n={'m':'male_diffuse','f':'female_diffuse'}[g];a=np.asarray(im(A+f'skins/textures/middleage_lightskinned_{n}.png').convert('RGB'),float)/255;h=a.shape[0]
    m=np.median(a[int(.1*h):int(.45*h),int(.25*h):int(.5*h)].reshape(-1,3),0);ix=pulauUV();a=a[ix[0],ix[1]];b=np.clip(a/m*.88,0,1);u=np.asarray(Image.fromarray((b*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)),float)/255;u=np.asarray(Image.fromarray((b*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)),float)/255;k=np.clip(1.1-np.abs(b-u).max(-1)/.5,.86,.97)[...,None];b=b*(1-k)+u*k;b=b*.12+.88*KD;b=np.dstack([b,np.ones(b.shape[:2])])
    return b[int(FC[1]*h):int(FC[3]*h),int(FC[0]*h):int(FC[2]*h)] if face else b
def polos(a,boxes,thr=.09):
    # hapus logo: titik yang warnanya beda dari sekitarnya diisi warna kain di dekatnya
    a=a.copy();h,w=a.shape[:2]
    for x0,y0,x1,y1 in boxes:
        s=np.s_[int(y0*h):int(y1*h),int(x0*w):int(x1*w)];c=a[s][...,:3];md=np.median(c.reshape(-1,3),0);m=np.abs(c-md).max(-1)>thr;m=np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(9)));_,ix=distance_transform_edt(m,return_indices=True);d=c[ix[0],ix[1]];b=np.asarray(Image.fromarray((d*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)),float)/255;a[s][...,:3]=np.where(m[...,None],b,c)
    return a
def gray(f,mean=.62,gam=1):
    a=np.asarray(im(f).convert('RGBA'),float)/255;l=a[...,:3]@[.3,.55,.15];w=a[...,3]>.5;l=l/(l[w].mean()+1e-6);l=np.clip(mean*(1+(l-1)*min(1,.3/(l[w].std()+1e-6))),0,1);al=np.clip(a[...,3]*1.25,0,1);return np.dstack([l,l,l,al])
def tint(f,fn=None,ao=1):
    a=np.asarray(im(f).convert('RGBA'),float)/255
    q=f.replace('_diffuse','_ao')
    if ao and os.path.exists(q):o=np.asarray(im(q).convert('L').resize((a.shape[1],a.shape[0])),float)/255;a[...,:3]*=(.45+.55*o)[...,None]
    if fn:a[...,:3]=np.clip(fn(a[...,:3]),0,1)
    return a
def lum(a):return (a@np.array([.3,.55,.15]))[...,None]
# ---------- mesh jadi: posisi, normal, warna, efek, tulang, uv
DB={};MO={};KUL=[];USE={}
def emit(n,P,F,U,FU,W,rect,col=1.,em=0.,N=None,uvf=None,keep=None):
    F=np.asarray(F);N=normals(P,F) if N is None else N
    if keep is not None:F,FU=F[keep],FU[keep]
    if not len(F):return
    key=F.astype(np.int64)*100000+FU;u,inv=np.unique(key.ravel(),return_inverse=True);vi,ti=u//100000,u%100000;Q=inv.reshape(-1,4);t=np.r_[Q[:,[0,1,2]],Q[:,[0,2,3]]];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    # urutan titik mengikuti segitiga, biar hemat waktu dipak
    o=np.argsort(np.arange(len(t)));f=t.ravel();uq,fi=np.unique(f,return_index=True);od=uq[np.argsort(fi)];rm=np.zeros(len(vi),int);rm[od]=np.arange(len(od));f=rm[f].reshape(-1,3);vi,ti=vi[od],ti[od]
    uv=U[ti].copy();uv=uvf(uv) if uvf else uv;x,y,w,h=rect;uv=np.c_[x+uv[:,0]*w,y+(1-uv[:,1])*h]
    k=np.argsort(-W[vi],axis=1)[:,:4];ww=np.take_along_axis(W[vi],k,1);ww/=ww.sum(1,keepdims=True)
    c=np.broadcast_to(np.asarray(col,float),(len(P),3))[vi];e=np.broadcast_to(np.asarray(em,float),(len(P),))[vi]
    if col is not None and rect in KUL:USE.setdefault(rect,[]).append(FU)
    DB[n]=[np.hstack([P[vi],N[vi],c,np.zeros((len(vi),1)),e[:,None],k,ww,uv]).astype(np.float32),f.astype(np.uint32)];print(n,len(vi),len(f),flush=True);return vi
def comps(F,n):
    p=np.arange(n)
    while 1:
        m=p[F].min(1);q=p.copy();np.minimum.at(q,F.ravel(),np.repeat(m,4));q=q[q]
        if (q==p).all():return p
        p=q
