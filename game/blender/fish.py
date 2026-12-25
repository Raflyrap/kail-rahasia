import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
import re
src=open('/home/user/mancing/data.js').read();FL=[]
for m in re.finditer(r"F\(('[^)]*)\)",src):
    a=eval('('+m.group(1).replace(',.',',0.')+')')
    if len(a)>=8:FL.append(a)
assert len(FL)==50,len(FL)
def her(T,Y,t):
    d=np.gradient(Y,T);i=np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-2);h=T[i+1]-T[i];u=(t-T[i])/h;return(2*u**3-3*u**2+1)*Y[i]+(u**3-2*u**2+u)*h*d[i]+(-2*u**3+3*u**2)*Y[i+1]+(u**3-u**2)*h*d[i+1]
TAB={ # x awal, x akhir, [t, atas, bawah, lebar]
'std':(1.,-1.02,[(0,.03,.03,.025),(.05,.14,.12,.1),(.18,.33,.28,.23),(.38,.47,.43,.31),(.58,.42,.39,.26),(.78,.24,.22,.14),(.92,.13,.12,.065),(1,.13,.13,.04)]),
'round':(1.,-.98,[(0,.04,.04,.03),(.05,.2,.16,.13),(.18,.5,.4,.28),(.4,.7,.62,.35),(.6,.62,.56,.29),(.8,.32,.3,.15),(.93,.16,.15,.07),(1,.17,.17,.04)]),
'sword':(1.02,-1.2,[(0,.04,.04,.035),(.05,.13,.1,.09),(.18,.32,.26,.21),(.35,.37,.36,.25),(.58,.27,.28,.19),(.8,.14,.14,.1),(.94,.07,.07,.05),(1,.08,.08,.04)]),
'shark':(1.25,-1.25,[(0,.04,.03,.05),(.05,.14,.07,.17),(.18,.29,.22,.29),(.38,.4,.33,.34),(.58,.32,.28,.27),(.78,.17,.16,.14),(.93,.09,.09,.07),(1,.1,.09,.04)]),
'whale':(1.3,-1.35,[(0,.16,.18,.14),(.03,.36,.36,.36),(.12,.56,.56,.6),(.3,.7,.7,.72),(.5,.62,.6,.62),(.7,.4,.34,.38),(.88,.2,.15,.17),(1,.12,.1,.1)]),
'puff':(.86,-.8,[(0,.07,.07,.08),(.04,.22,.22,.24),(.15,.52,.5,.52),(.42,.74,.78,.76),(.65,.6,.64,.62),(.84,.27,.27,.27),(1,.13,.13,.09)]),
'moon':(.98,-.86,[(0,.05,.05,.04),(.05,.3,.28,.14),(.2,.68,.66,.3),(.45,.95,.95,.38),(.7,.84,.84,.3),(.9,.5,.5,.14),(1,.3,.3,.05)]),
'squid':(1.35,-.1,[(0,.02,.02,.02),(.08,.1,.1,.1),(.3,.27,.27,.27),(.6,.41,.41,.41),(.85,.42,.42,.42),(1,.34,.34,.34)])}
def fish(i):
    if FL[i][2]=='duyung':
        from duyung import putri
        return putri(i)
    n,r,sh,a,b,c,lo,hi,*X=FL[i];rg=random.Random(i*7+3);o=[];dk=lt(c,-.45);A,B,C=hx(a),hx(b),hx(c)
    spd=[(rg.random(),rg.uniform(-.2,.95),rg.choice([-1,1]),rg.uniform(.05,.1)) for _ in range(26)]
    if sh in TAB or sh in('long','dragon'):
        if sh in TAB:
            x0,x1,T=TAB[sh];N=52;seg=26;cen=lambda t:np.array([x0+(x1-x0)*t,0,0])
        else:
            D=sh=='dragon';k=1.0 if D else .78;x0,x1=1.2,-1.75 if D else -1.45;T=[(0,.05,.05,.06),(.03,.15*k,.13*k,.15*k),(.09,.27*k,.22*k,.26*k),(.17,.24*k,.24*k,.24*k),(.3,.3*k,.28*k,.28*k),(.6,.25*k,.23*k,.22*k),(.85,.13*k,.12*k,.1*k),(1,.05,.05,.03)];N=66;seg=20
            cen=lambda t:np.array([x0+(x1-x0)*t,(.3 if D else .2)*S(t*7.2+.2)*min(1,t*4)+(.16 if D else 0)*(1-t),0])
        T=np.array(T);ts=np.unique(np.r_[np.linspace(0,.08,7),np.linspace(.08,1,N-6)]);top,bot,wid=[np.maximum(her(T[:,0],T[:,q],ts),.004) for q in(1,2,3)]
        an=np.linspace(0,2*PI,seg,endpoint=False);G=[];UU=[]
        for t,p,q,w in zip(ts,top,bot,wid):
            e=cen(t);d=cen(min(1,t+.01))-cen(max(0,t-.01));d/=np.linalg.norm(d);u=np.array([-d[1],d[0],0]);u=u if u[1]>0 else -u;R=[]
            for h in an:
                s=S(h);kk=K(h);R.append(e+u*(p if s>0 else q)*s+np.array([0,0,w*np.sign(kk)*abs(kk)**.88]));UU.append((t,s,kk))
            G.append(R)
        t,v,z=np.array(UU).T;PP=np.array([p for R in G for p in R]);no=nz(PP,3.2,i)
        k=mx_(np.tile(B,(len(t),1)),A,ss(-.42,.18,v+.12*no));k=mx_(k,lt(a,-.3),ss(.35,1,v)*.75);k=mx_(k,lt(a,.35),np.exp(-((v-.28)/.16)**2)*.4);k*=(1+.07*no)[:,None]
        if sh in('std','round','sword','moon'):k*=(1-.34*np.exp(-((t-(.25 if sh!='moon' else .3)-.05*(1-v*v))/.013)**2)*(np.abs(v)<.78))[:,None]
        if sh in('std','round'):k=mx_(k,lt(a,.25),.16*(S_(t*95)*S_(v*15+np.floor(t*15)*PI)>.35)*ss(.28,.36,t)*ss(-.5,0,v))
        if sh=='shark':
            for g in(.27,.3,.33):k*=(1-.4*np.exp(-((t-g-.02*v)/.006)**2)*ss(-.5,-.2,v)*ss(.45,.2,v))[:,None]
        if sh=='whale':k*=(1-.2*(S_(np.arctan2(v,np.abs(z))*34)>.3)*ss(-.35,-.55,v)*ss(.62,.5,t))[:,None]
        if sh in('long','dragon'):k*=(1-.16*(S_(t*(120 if sh=='dragon' else 80))>.2)*ss(-.1,-.4,v))[:,None]
        if sh=='moon':
            for cx,cy,cr in((-.3,.35,.2),(-.15,-.42,.26),(.3,.55,.13),(-.5,-.05,.12),(.35,-.35,.1),(-.05,.72,.1)):
                q=np.hypot(PP[:,0]-cx,PP[:,1]-cy)/cr;k=mx_(k,hx('#cdb974'),ss(1,.8,q)*.8);k=mx_(k,hx('#fff9da'),np.exp(-((q-1.05)/.12)**2)*.7)
        if 'stripe' in X:k=mx_(k,C,ss(.25,.6,S_(t*30+v*1.2+.6))*ss(.27,.33,t)*ss(.95,.88,t)*ss(-.55,-.1,v)*.92)
        if 'spot' in X:
            for q,(st,sv,sg,sr) in enumerate(spd):
                j=np.argmin((t-(.2+.72*st))**2+((v-sv))**2*.3+(np.sign(z)!=sg)*9);d=np.linalg.norm(PP-PP[j],axis=1);k=mx_(k,C if q%3 else hx('#ffffff'),ss(sr*1.25,sr*.75,d)*.95)
        k=np.clip(k,0,1);o.append(outward(surf(G,lambda P:k,cv=True,cap=True,closed=False,em=.12 if 'glow' in X else 0)))
        ff=lambda q,t:float(np.interp(t,ts,q));H=lambda t:cen(t)+[0,ff(top,t),0];U=lambda t:cen(t)-[0,ff(bot,t),0]
        def on(t,s,sg,off=0):
            h=math.asin(s);w=ff(wid,t)*abs(K(h))**.88;return cen(t)+[0,(ff(top,t) if s>0 else ff(bot,t))*s,sg*(w+off)]
    # ---- sirip, mata, mulut
    def mouth(t1,s0,s1,w=.014):
        for g in(-1,1):o.append(tube([on(q*t1+.004,s0+(s1-s0)*q**1.6,g,.004) for q in np.linspace(0,1,6)],[w,w,w,w,w*.8,w*.5],lt(a,-.75),seg=5,k=2))
    def pect(t,s,L,ang=.5,w=.3,up=0):
        for g in(-1,1):
            p=on(t,s,g,-.02);d=np.array([-K(ang),-.34+up,g*S(ang)*1.15]);d/=np.linalg.norm(d);o.append(fan([p+[w*.32,.05,0],p+[0,0,0],p+[-w*.26,-.07,0]],[p+d*L*.72+[w*.7,.1,0],p+d*L*1.02+[0,.03,0],p+d*L*.8+[-w*.35,-.16,0]],c,n=11,m=4,wave=.012,nrm=(0,.6,g)))
    def tail(x,h,sp,L,fork=.45,y=0,up=1,dn=1):
        o.append(fan([(x+.05,y+h,0),(x,y,0),(x+.05,y-h,0)],[(x-L,y+sp*up,0),(x-L*.86,y+sp*.62*up,0),(x-L*(1-fork),y,0),(x-L*.86,y-sp*.62*dn,0),(x-L*dn**.4,y-sp*dn,0)],c,n=22,m=6,wave=.018))
    def dorsal(t0,t1,h,lean=.3,pk=.35,bott=False,n=18,edge=None):
        Q=U if bott else H;sg=-1 if bott else 1;ba=[Q(q)-[0,sg*.03,0] for q in np.linspace(t0,t1,8)];hh=[h*float(ss(0,pk,u)*(1-.62*ss(pk,1,u))+.12) for u in np.linspace(0,1,8)];o.append(fan(ba,[p+[-lean*k,sg*k,0] for p,k in zip(ba,hh)],c,edge,n=n,m=5,wave=.014))
    def eyes(t,s,r_,out=.45,ir='#3a2410',fw=.35):
        for g in(-1,1):
            p=on(t,s,g,-r_*out);o.append(eye(r_,p,(fw,.1,g),ir));o.append(tube([p+np.array([r_*1.02*K(q),r_*1.02*S(q),g*r_*.22]) for q in np.linspace(0,2*PI,13)],r_*.13,lt(a,-.35),seg=5,k=1,round_=False))
    ir='#c9861a' if r<3 else('#d11f3a' if sh in('dragon','shark') else '#e6a81e')
    if sh=='std':tail(-1,.12,.46,.62);dorsal(.26,.76,.3);dorsal(.6,.84,.2,bott=True);pect(.32,-.25,.42);pect(.45,-.82,.28,.25);eyes(.135,.3,.105,ir=ir);mouth(.1,-.5,.2)
    if sh=='round':tail(-.96,.16,.5,.55,.25);dorsal(.2,.84,.34,.2,.5);dorsal(.55,.87,.28,.2,bott=True);pect(.34,-.2,.46);pect(.44,-.85,.36,.2);eyes(.15,.28,.13,ir=ir);mouth(.085,-.5,.16,.016)
    if sh=='sword':
        tail(-1.18,.07,.78,.55,.72);dorsal(.2,.66,.72,.35,.22,n=26,edge=lt(a,.3));dorsal(.62,.78,.24,bott=True);pect(.3,-.4,.62,.35,.2);eyes(.14,.25,.095,ir=ir);mouth(.13,-.6,-.05);o.append(tube([(.93,.02,0),(1.35,.05,0),(1.85,.09,0),(2.15,.11,0)],[.085,.05,.024,.006],lambda P:mx(lt(a,-.1),lt(c,-.3),ss(1,2,P[:,0])),seg=9))
    if sh=='shark':
        tail(-1.22,.09,.62,.6,.62,up=1.35,dn=.75);dorsal(.36,.55,.62,.42,.45,n=12);dorsal(.76,.85,.16,.2,n=8);dorsal(.7,.8,.16,.2,bott=True,n=8);pect(.36,-.45,.85,.62,.42);eyes(.14,.22,.085,ir=ir,out=.5);mouth(.17,-.42,-.62,.02)
        for g in(-1,1):
            for q in range(6):o.append(lathe([(.022,0),(.014,-.04),(.002,-.075)],'#ffffff',seg=6,k=1,loc=on(.05+q*.021,-.5-.015*q,g)))
    if sh=='whale':
        for g in(-1,1):o.append(fan([(-1.18,.04,g*.03),(-1.34,.05,g*.05),(-1.42,.04,g*.02)],[(-1.5,.16,g*.95),(-1.86,.2,g*.78),(-1.68,.1,g*.05)],a,lt(c,.05),n=13,m=6,wave=.02,sc=.03,nrm=(0,1,0)))
        dorsal(.6,.72,.2,.25,n=9);pect(.34,-.45,1.05,.7,.55);eyes(.17,.08,.125,ir=ir,out=.4,fw=.25);mouth(.2,-.12,-.02,.022)
    if sh=='puff':
        tail(-.76,.12,.3,.42,.12);dorsal(.66,.86,.24,.25);pect(.42,-.05,.36,.7);eyes(.19,.42,.17,ir=ir,out=.35);o.append(tube([(.85+.02*K(2*q),.085*S(q)-.02,.1*K(q)) for q in np.linspace(0,2*PI,17)],.045,lt(a,.25),seg=8,k=1,round_=False))
        for j in range(64):
            y=1-2*(j+.5)/64;q=j*2.39996;R_=math.sqrt(1-y*y);d=np.array([R_*K(q),y,R_*S(q)])
            if d[0]>.72 or d[0]<-.85 or(abs(d[2])>.4 and .15<d[1]<.7 and d[0]>.25):continue
            t_=float(np.clip(.44-d[0]*.42,.05,.92));h=math.atan2(d[1],abs(d[2]));p=on(t_,S(h),np.sign(d[2]));d[0]*=.5;o.append(tube([p-d*.03,p+d*.1,p+d*.19-[.03,0,0]],[.05,.028,.004],c if j%2 else lt(c,.3),seg=6,k=1))
    if sh=='moon':
        dorsal(.42,.74,.72,.55,.55,n=16);dorsal(.42,.74,.72,.55,.55,bott=True,n=16);o.append(fan([(-.8,.4,0),(-.87,0,0),(-.8,-.4,0)],[(-1.45,.95,0),(-1.15,.42,0),(-1.05,0,0),(-1.15,-.42,0),(-1.45,-.95,0)],c,n=22,m=6));pect(.36,-.05,.5,.7);eyes(.2,.18,.16,ir=ir,out=.45);mouth(.12,-.3,.06,.02)
    if sh in('long','dragon'):
        q=np.linspace(.2,.985,16);ba=[H(t)-[0,.02,0] for t in q];o.append(fan(ba,[p+[-.1,(.3 if D else .17)*S(min(1,u*3+.25)*PI/2)*(1-.3*u)+(.05 if j%2 else 0),0] for j,(p,u) in enumerate(zip(ba,np.linspace(0,1,16)))],c,lt(c,.35),n=44,m=4,sc=.3 if D else .12,wave=.02));e=cen(1);tail(e[0]+.03,.03,.34 if D else .24,.55 if D else .4,.3,y=e[1]);eyes(.075,.42,.1 if D else .07,ir=ir,out=.4);mouth(.09,-.5,.05,.013)
        if D:
            pect(.27,-.35,.8,.75,.4,.25);pect(.62,-.4,.4,.6,.25,.1);hp=cen(.13)
            for g in(-1,1):
                for m_ in range(6):w=-.5+m_*.42;st=hp+np.array([-.05-.03*m_,.2*S(w)+.02,g*.2*K(w)]);o.append(tube([st,st+[-.2,.13*S(w)+.05,g*.1],st+[-.42,.2*S(w)+.02,g*.1]],[.05,.035,.005],lt(c,-.05 if m_%2 else .2),seg=6))
                o.append(tube([(1.16,cen(.02)[1]-.02,g*.09),(1.42,.05,g*.3),(1.3,-.22,g*.5),(1.05,-.3,g*.55)],[.026,.02,.013,.004],lt(c,.2),seg=6))
        else:
            for g in(-1,1):
                for q_ in(0,1):o.append(tube([(1.15,-.02,g*.09),(1.36,-.05-.08*q_,g*(.2+.05*q_)),(1.5,-.2-.05*q_,g*(.27+.05*q_))],[.017,.012,.003],dk,seg=5))
            pect(.17,-.3,.24,.6,.16)
    if sh=='squid':
        for g in(-1,1):o.append(fan([(1.22,0,g*.05),(.95,0,g*.17),(.6,0,g*.3)],[(1.05,.02,g*.42),(.72,.04,g*.62),(.42,.0,g*.42)],c,n=12,m=4,nrm=(0,1,0)))
        o.append(ball((.3,.33,.33),lambda P:mx(b,a,ss(-.3,.25,P[:,1])),(-.24,0,0),seg=16));o.append(tube([(-.06,.4*S(q),.4*K(q)) for q in np.linspace(0,2*PI,17)],.045,lt(c,.15),seg=6,k=1,round_=False))
        for g in(-1,1):o.append(eye(.15,(-.24,.06,g*.27),(.15,.1,g),ir))
        for j in range(9):
            q=j/9*2*PI;L=1.05+.25*(j%3);p=[np.array([-.42-L*u,(S(q)*(.2+.22*u)+.09*S(u*7+j)),K(q)*(.2+.22*u)+.07*K(u*6+j)]) for u in np.linspace(0,1,7)];o.append(tube(p,[.075,.07,.06,.05,.04,.028,.01 if j%4 else .05],lambda P:mx(c,b,ss(-.4,-1.6,P[:,0])*.6),seg=7))
    if sh=='ray':
        def sf(sd):
            G=[]
            for q in np.linspace(-1,1,31):
                l0=.95-1.02*abs(q)**1.5;l1=-.72+.5*abs(q)**.8;R=[]
                for u in np.linspace(0,1,13):th=max(0,1-abs(q)**1.3)**1.2*max(0,S(PI*min(1,u**.62)))**.75*(.23 if sd>0 else .14);R.append((l0+(l1-l0)*u,sd*th+.3*abs(q)**2.2,q*1.42))
                G.append(R)
            def cc(P):
                e=np.abs(P[:,2])/1.42;n_=nz(P,2.2,i)
                if sd<0:return np.clip(mx(b,lt(b,-.12),e),0,1)
                k=mx(a,lt(a,-.32),np.clip(e+.3*n_,0,1));k=mx_(k,C,ss(.72,1,e+.1*n_)*.6)
                if 'spot' in X:
                    for q,(st,sv,sg,sr) in enumerate(spd[:20]):d=np.hypot(P[:,0]-(.5-st*.95),P[:,2]-sg*(.18+.95*max(sv,0)));k=mx_(k,C if q%3 else hx('#ffffff'),ss(sr*1.3,sr*.8,d))
                return np.clip(k,0,1)
            q=surf(G,cc)
            if sum(p.normal.y*p.area for p in q.data.polygons)*sd<0:q.data.flip_normals()
            return q
        o+=[sf(1),sf(-1),tube([(-.6,.02,0),(-1.1,.05,0),(-1.7,.16,0),(-2.25,.1,0)],[.075,.04,.022,.005],lambda P:mx(a,c,ss(-.8,-2,P[:,0])),seg=8),fan([(-.62,.1,0),(-.85,.09,0)],[(-.85,.36,0),(-1.05,.3,0)],c,n=8,m=3)]
        for g in(-1,1):o+=[ball((.13,.1,.1),a,(.55,.19,g*.2),seg=10),eye(.085,(.57,.24,g*.23),(.35,.25,g),ir),fan([(.8,.06,g*.12),(.72,.05,g*.2)],[(1.12,.02,g*.14),(1.05,.0,g*.26)],c,n=6,m=3,nrm=(0,1,0))]
        H=lambda t:np.array([.95-1.67*t,.21,0])
    if sh=='jelly':
        G=[]
        for r_,y in cat([(.02,.86),(.3,.83),(.58,.68),(.78,.42),(.87,.12),(.86,-.08),(.8,-.15),(.7,-.06),(.62,.14),(.4,.36),(.02,.44)],4):
            w=float(ss(.35,-.1,y));G.append([(max(r_,.01)*K(q)*(1+.035*K(q*12)*w),y+.05*K(q*12)*float(ss(.2,-.1,y)),max(r_,.01)*S(q)*(1+.035*K(q*12)*w)) for q in np.linspace(0,2*PI,36,endpoint=False)])
        o.append(surf(G,lambda P:np.clip(mx_(mx(c,a,ss(-.15,.35,P[:,1])),lt(b,.2),ss(.45,.85,P[:,1])*.8+.35*(K_(np.arctan2(P[:,2],P[:,0])*8)>.75)*ss(.75,.3,P[:,1])),0,1),cv=True,cap=True,em=.3))
        for j in range(12):
            q=j*PI/6;L=.9+.35*(j%3);p=[np.array([K(q+.3*S(u*5+j))*(.62-.12*u),-.02-L*u,S(q+.3*S(u*5+j))*(.62-.12*u)]) for u in np.linspace(0,1,8)];o.append(tube(p,np.linspace(.035,.008,8),c if j%2 else b,seg=5,k=2,em=.3))
        for j in range(5):
            q=j*1.257;U_=np.linspace(0,1,9);p0=[np.array([K(q)*.16+.08*S(u*6+j),.4-1.35*u,S(q)*.16+.08*K(u*6+j)]) for u in U_];o.append(fan(p0,[p+np.array([K(q),0,S(q)])*(.16*(1-u*.7)+.05*(k%2)) for k,(p,u) in enumerate(zip(p0,U_))],b,a,n=30,m=3,wave=.05,nrm=(-S(q),0,K(q)),em=.3))
        for g in(-1,1):o.append(eye(.12,(.72,.26,g*.42),(.7,0,g*.55),ir))
        H=lambda t:np.array([0,.86,0])
    # ---- hiasan
    if 'horn' in X:
        t0={'dragon':.13,'ray':.18,'whale':.16}.get(sh,.2)
        for g in(-1,1):
            p=H(t0)+[0,-.05,g*(.12 if sh!='whale' else .26)];L=.8 if sh=='dragon' else .6;o.append(tube([p,p+[-.12*L,.35*L,g*.14*L],p+[-.5*L,.62*L,g*.26*L],p+[-.85*L,.6*L,g*.24*L]],[.085,.07,.045,.005],lambda P:mx('#b98f57','#fff6dc',np.clip(ss(p[1],p[1]+.5,P[:,1])+.15*S_(P[:,0]*60),0,1)),seg=9))
    if 'spike' in X:
        for j,t_ in enumerate(np.linspace(.2,.8,7)):p=H(t_)-[0,.05,0];h=.34*S(PI*(j+1.2)/8.4)+.1;o.append(tube([p,p+[-.06,h*.6,0],p+[-.17,h*1.1,0]],[.1,.06,.005],lambda P:mx('#ff4a1a','#ffe08a',ss(p[1],p[1]+h,P[:,1])),seg=8,em=.55))
    if 'crown' in X:p=H(.26 if sh!='moon' else .4);z_=.3 if sh in('whale','moon') else .2;o.append(crown(z_,loc=p+[0,z_*.42,0],rot=(0,0,-.08)))
    if 'palm' in X:
        p=H(.52);o.append(tf(join(palm(4.4,-.5,5,nf=9)),p-[0,.06,0],(0,0,.1),.27));o.append(ball((.5,.12,.4),lambda P:mx('#3f8f3f','#6cc55a',ss(-.05,.12,P[:,1])),p-[0,.03,0],seg=16))
        for j in range(3):o.append(rock(.12,'#a39a86',j,loc=p+[.35-.3*j,.05,.2*(-1)**j],seg=10))
    if 'lamp' in X:p=H(.1);o+=[tube([p,p+[.05,.5,0],p+[.45,.72,0],p+[.72,.5,0]],[.06,.045,.03,.02],c,seg=8),ball(.17,'#fff0a0',p+[.75,.36,0],seg=14,em=1),tube([p+[.75+.12*K(q),.5,.12*S(q)] for q in np.linspace(0,2*PI,13)],.03,lt(c,-.2),seg=5,k=1,round_=False)]
    if 'glow' in X:
        for j in range(8):q=j*PI/4;o.append(ball(.05+.02*(j%2),'#fff3a8',(K(q)*1.25,S(q)*1.02+.05,.25 if j%2 else -.25),seg=8,em=1))
    fin(f'f{i}',o,ao=.5,dist=.55)
if __name__=='__main__':
    reset();a,b=int(sys.argv[1]),int(sys.argv[2])
    for i in range(a,b):fish(i)
    done(f'fish{a:02d}')
