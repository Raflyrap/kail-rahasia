# hewan pulau, semuanya desain sendiri. Menghadap +z. sway/10 = kode bagian: 1-8 kaki (fase), 9 kepala/capit, 10 sayap lipat, 11 sayap buka
import sys;from lib import *
c_=lambda n:n/10
def leg(P,r,col,n):return tube(P,r,col,seg=6,k=2,sway=c_(n))
def mata(x,y,z,r,sw=0):return [ball(r,'#ffffff',(x,y,z),seg=9,sway=sw),ball(r*.62,'#10131c',(x*1.06,y+r*.1,z+r*.55),seg=8,sway=sw),ball(r*.24,'#ffffff',(x*1.06+r*.2,y+r*.45,z+r*1.02),seg=5,em=1,sway=sw)]
def kepiting():
    # warna dasar terang supaya bisa diwarnai per ekor
    A='#ffffff';L=[]
    sh=ball((.36,.17,.27),lambda P:mx_(mx('#b9a9a2','#ffffff',ss(-.1,.12,P[:,1])),hx('#fff3dc'),ss(-.02,-.12,P[:,1])),(0,.27,0),seg=22);P=co(sh);P[:,0]*=1+.18*ss(-.2,.15,P[:,2]);setco(sh,P);L.append(sh)
    for x,z,r in((-.14,-.02,.05),(.14,-.02,.05),(0,-.12,.06),(-.07,.1,.035),(.07,.1,.035)):L.append(ball((r,r*.35,r),'#ffe9d2',(x,.435-.25*(x*x+z*z)*2,z),seg=9))
    for s in(-1,1):
        L.append(tube([(s*.1,.36,.2),(s*.12,.47,.24),(s*.125,.52,.25)],[.028,.024,.026],'#e8d8d0',seg=6));L+=mata(s*.127,.565,.26,.062)
        for i in range(4):
            z=.13-.105*i;a=.5-.36*i;x0=.3;L.append(leg([(s*x0,.25,z),(s*(x0+.17),.37,z+a*.12),(s*(x0+.30),.2,z+a*.26),(s*(x0+.36),.0,z+a*.33)],[.045,.04,.03,.008],lambda P:mx('#8d7d78',A,ss(.0,.3,P[:,1])),1+(i*2+(4 if s>0 else 0))%8))
        L.append(tube([(s*.3,.27,.2),(s*.45,.3,.32),(s*.43,.34,.46)],[.05,.05,.055],A,seg=7,sway=c_(9)))
        big=1.25 if s>0 else 1
        L.append(ball((.105*big,.085*big,.14*big),lambda P:mx('#d9c6be',A,ss(-.08,.06,P[:,1])),(s*.42,.36,.56),(0,-s*.35,0),seg=14,sway=c_(9)))
        L.append(tube([(s*.47,.37,.64),(s*.46,.39,.76),(s*.37,.38,.83)],[.055*big,.042*big,.008],A,seg=7,sway=c_(9)));L.append(tube([(s*.37,.35,.65),(s*.34,.35,.75),(s*.33,.36,.81)],[.04*big,.03*big,.008],A,seg=7,sway=c_(9)))
    L.append(tube([(-.07,.2,.265),(0,.18,.28),(.07,.2,.265)],.012,'#5a3a3a',seg=5));fin('h_kepiting',L,ao=.45,dist=.25)
def penyu():
    L=[];N=18
    def cs(P):
        x,z=P[:,0]/.52,P[:,2]/.64;u=x*2.4;v=z*2.6;g=np.minimum(np.abs((u+.5*(np.floor(v)%2)+.5)%1-.5),np.abs(v%1-.5));r=np.hypot(x,z);k=ss(.03,.13,.5-np.maximum(np.abs((u+.5*(np.floor(v)%2))%1-.5),np.abs(v%1-.5)))
        c=mx_(mx('#d8c58a','#d8c58a',x*0),mx('#5d7a45','#8fa85c',ss(-.4,.6,nz(P,5))),k);return mx_(c,hx('#c9b06f'),ss(.86,.95,r))
    b=ball((.52,.3,.64),cs,(0,0,0),seg=40);P=co(b);P[:,1]=np.where(P[:,1]<0,P[:,1]*.25,P[:,1]);P[:,0]*=1-.18*ss(.0,-.64,P[:,2]);setco(b,P);paint(b,cs);tf(b,(0,.2,0));L.append(b)
    L.append(ball((.46,.1,.56),'#efe2b4',(0,.17,.0),seg=20));sk=lambda P:mx('#4f7a5e','#9cc48a',np.clip(.5+.9*nz(P,9),0,1))
    for s in(-1,1):
        f=tube([(s*.36,.2,.34),(s*.62,.17,.42),(s*.86,.1,.26),(s*1.0,.05,.02)],[.1,.14,.11,.02],sk,seg=10,k=4,sway=c_(1 if s>0 else 5));P=co(f);P[:,1]=.17+(P[:,1]-.17)*.42-.05*np.abs(P[:,0]);setco(f,P);L.append(f)
        f=tube([(s*.3,.18,-.42),(s*.46,.13,-.56),(s*.52,.07,-.74)],[.08,.1,.02],sk,seg=8,k=3,sway=c_(5 if s>0 else 1));P=co(f);P[:,1]=.13+(P[:,1]-.13)*.5;setco(f,P);L.append(f)
    L.append(tube([(0,.2,.5),(0,.27,.7)],[.12,.12],sk,seg=12,sway=c_(9)));h=ball((.145,.13,.19),sk,(0,.32,.84),seg=18,sway=c_(9));L.append(h)
    for s in(-1,1):L+=mata(s*.105,.36,.9,.045,c_(9))
    L.append(tube([(-.07,.285,.985),(0,.275,1.02),(.07,.285,.985)],.01,'#33463a',seg=5,sway=c_(9)));L.append(tube([(0,.17,-.58),(0,.12,-.74)],[.05,.01],sk,seg=6));fin('h_penyu',L,ao=.45,dist=.3)
def umang():
    L=[];pts=[];r=[]
    for i in range(34):
        t=i/33;a=t*PI*5.6;q=.17*(1-t)**1.05+.006;pts.append((K(a)*q,.23+.42*t,-.12+S(a)*q-.2*t));r.append(.15*(1-t)**1.05+.012)
    L.append(tube(pts,r,lambda P:mx('#ffffff','#d59a72',.5+.5*S_(P[:,1]*34+P[:,0]*9)),seg=12,k=2));B='#ff8a5a'
    L.append(ball((.13,.09,.14),B,(0,.14,.1),seg=14))
    for s in(-1,1):
        L.append(tube([(s*.05,.18,.18),(s*.06,.29,.23)],.018,B,seg=6));L+=mata(s*.062,.325,.235,.042)
        for i in range(3):L.append(leg([(s*.09,.13,.1-.06*i),(s*.23,.19,.13-.1*i),(s*.32,.0,.15-.14*i)],[.032,.028,.007],B,1+(i*2+(4 if s>0 else 0))%8))
        L.append(tube([(s*.09,.13,.18),(s*.17,.13,.28),(s*.12,.12,.4)],[.035,.06 if s>0 else .045,.012],lt(B,.1),seg=8,sway=c_(9)))
    fin('h_umang',L,ao=.45,dist=.2)
def camar():
    w=lambda P:mx('#d5dfe8','#ffffff',ss(.35,.6,P[:,1]));L=[]
    L.append(tube([(0,.5,-.42),(0,.52,-.2),(0,.55,.06),(0,.62,.25),(0,.76,.33)],[.05,.14,.185,.14,.09],w,seg=16,k=4));L.append(ball((.105,.105,.125),'#ffffff',(0,.84,.37),seg=16));L.append(tube([(0,.83,.47),(0,.82,.58),(0,.79,.64)],[.036,.027,.006],'#ffb02e',seg=8));L.append(fan([(-.05,.51,-.38),(.05,.51,-.38)],[(-.12,.48,-.68),(.12,.48,-.68)],'#ffffff','#39424e',n=8,m=3,nrm=(0,1,0)))
    for s in(-1,1):
        L+=mata(s*.083,.87,.42,.026);L.append(leg([(s*.075,.42,.02),(s*.08,.2,.0),(s*.08,.03,.02)],.017,'#ff9d2e',1 if s>0 else 5));L.append(fan([(s*.08-.012,.02,-.02),(s*.08+.012,.02,-.02)],[(s*.08-.075,.012,.14),(s*.08+.075,.012,.14)],'#ff9d2e',n=6,m=2,nrm=(0,1,0),wave=.004,sway=c_(1 if s>0 else 5)))
        f=ball((.045,.13,.36),lambda P:mx_(mx('#8f9dac','#b9c5d1',ss(-.1,.12,P[:,1])),hx('#2c343e'),ss(-.2,-.3,P[:,2])),(s*.165,.58,-.12),(.16,0,0),seg=16,sway=c_(10));L.append(f)
        G=[]
        for x in np.linspace(0,1,12):
            l=.19*(1-x**2.2)+.03;G.append([(s*(.12+x*1.05),.64+.05*S(x*PI),.1-.28*x*x-(u-.5)*2*l) for u in np.linspace(0,1,6)])
        L.append(surf(G,lambda P:mx_(mx('#ffffff','#a9b8c8',ss(.05,-.2,P[:,2])),hx('#2f3a46'),ss(1.0,1.1,np.abs(P[:,0]))),closed=False,sway=c_(11)))
    fin('h_camar',L,ao=.35,dist=.25)
def katak():
    sk=lambda P:mx_(mx('#f4f2c4','#ffffff',P[:,1]*0),mx('#58a845','#8ed05c',np.clip(.5+1.2*nz(P,7),0,1)),ss(-.09,-.01,P[:,1]));L=[ball((.21,.16,.26),sk,(0,.19,0),seg=20),ball((.18,.115,.16),sk,(0,.24,.19),seg=18)]
    for s in(-1,1):
        L.append(ball(.07,sk,(s*.105,.34,.22),seg=12));L+=mata(s*.112,.36,.255,.052);L.append(tube([(s*.15,.16,.16),(s*.23,.1,.2),(s*.22,.02,.28)],[.045,.035,.03],sk,seg=8));L.append(ball((.06,.015,.05),'#6fb54e',(s*.22,.015,.3),seg=8))
        L.append(tube([(s*.14,.17,-.12),(s*.29,.2,.02),(s*.27,.08,-.18)],[.08,.075,.045],sk,seg=9,sway=c_(1)));L.append(ball((.06,.018,.13),'#6fb54e',(s*.29,.02,-.1),seg=9,sway=c_(1)))
    L.append(tube([(-.13,.225,.31),(0,.215,.352),(.13,.225,.31)],.01,'#2f5a2c',seg=5));fin('h_katak',L,ao=.45,dist=.2)
def bangau():
    w=lambda P:mx('#cfdbe2','#ffffff',ss(.9,1.3,P[:,1]));L=[tube([(0,1.0,-.52),(0,1.05,-.25),(0,1.14,.05),(0,1.24,.22)],[.03,.15,.19,.1],w,seg=16,k=4)]
    L.append(tube([(0,1.2,.18),(0,1.38,.34),(0,1.58,.28),(0,1.78,.24),(0,1.92,.33)],[.09,.06,.048,.045,.06],'#ffffff',seg=10,k=5,sway=c_(9)));L.append(ball((.07,.07,.1),'#ffffff',(0,1.94,.37),seg=12,sway=c_(9)));L.append(tube([(0,1.93,.45),(0,1.9,.62),(0,1.86,.8)],[.028,.02,.004],'#f2b134',seg=7,sway=c_(9)));L.append(tube([(0,1.99,.32),(0,2.0,.16),(0,1.93,.02)],[.022,.018,.003],'#34445c',seg=6,sway=c_(9)))
    for s in(-1,1):
        L+=mata(s*.058,1.96,.41,.02,c_(9));L.append(ball((.05,.14,.38),lambda P:mx('#9fb2bf','#e8eff3',ss(-.12,.1,P[:,1])),(s*.16,1.1,-.12),(.12,0,0),seg=14));L.append(leg([(s*.07,.95,.0),(s*.075,.5,-.04),(s*.075,.02,.02)],[.028,.017,.015],'#3b4650',1 if s>0 else 5))
        for a in(-.5,0,.5):L.append(leg([(s*.075,.02,.02),(s*.075+S(a)*.16,.012,.02+K(a)*.16)],[.012,.006],'#3b4650',1 if s>0 else 5))
    fin('h_bangau',L,ao=.35,dist=.3)
def kadal():
    sk=lambda P:mx_(mx('#4a4350','#7d6d72',np.clip(.5+1.1*nz(P,6),0,1)),hx('#ff8a3a'),.9*ss(.35,.8,S_(P[:,2]*17)*.5+.5)*ss(.13,.2,P[:,1]));L=[tube([(0,.05,-1.05),(0,.07,-.7),(0,.12,-.36),(0,.15,-.05),(0,.16,.22),(0,.18,.42)],[.008,.045,.095,.135,.115,.085],sk,seg=14,k=5)]
    L.append(ball((.1,.075,.16),sk,(0,.2,.46),seg=16,sway=c_(9)));L.append(tube([(-.075,.175,.54),(0,.165,.615),(.075,.175,.54)],.008,'#241d28',seg=5,sway=c_(9)))
    for i in range(7):z=.24-.11*i;L.append(tube([(0,.27-.05*abs(i-3)/3,z),(0,.37-.06*abs(i-3)/3,z-.05)],[.03,.004],'#ffb04a',seg=6,em=.35))
    for s in(-1,1):
        L+=mata(s*.078,.235,.5,.033,c_(9))
        for j,z in enumerate((.2,-.22)):L.append(leg([(s*.09,.14,z),(s*.24,.15,z+(.06 if j==0 else -.05)),(s*.29,.01,z+.1)],[.042,.034,.02],sk,(1 if (s>0)==(j==0) else 5)))
    fin('h_kadal',L,ao=.45,dist=.25)
def lumba():
    sk=lambda P:mx_(mx('#3f6f98','#6ba0c6',ss(.0,.3,P[:,1])),hx('#f1f7fa'),ss(-.03,-.15,P[:,1]));L=[tube([(0,0,-1.25),(0,.03,-.9),(0,.03,-.4),(0,.02,.15),(0,.0,.6),(0,-.03,.9),(0,-.07,1.03),(0,-.09,1.25)],[.045,.12,.24,.31,.27,.19,.075,.045],sk,seg=20,k=5)]
    L.append(tube([(0,.24,.12),(0,.46,-.05),(0,.58,-.24)],[.15,.085,.008],'#3f6f98',seg=10,k=4,flat=1));P=co(L[-1]);P[:,0]*=.32;setco(L[-1],P)
    for s in(-1,1):
        f=tube([(s*.2,-.1,.42),(s*.46,-.24,.22),(s*.6,-.32,.02)],[.12,.08,.008],'#3f6f98',seg=9,k=3);P=co(f);m=P.mean(0);P[:,1]=np.interp(np.abs(P[:,0]),[.2,.6],[-.1,-.32])+(P[:,1]-np.interp(np.abs(P[:,0]),[.2,.6],[-.1,-.32]))*.35;setco(f,P);L.append(f)
        f=tube([(0,.0,-1.2),(s*.26,.0,-1.42),(s*.46,.0,-1.6)],[.1,.09,.008],'#3f6f98',seg=9,k=3);P=co(f);P[:,1]*=.3;setco(f,P);L.append(f);L+=mata(s*.17,.03,.8,.032)
    fin('h_lumba',L,ao=.3,dist=.3)
def siput():
    L=[];P=[(0,.05,-.42),(0,.07,-.2),(0,.08,.1),(0,.12,.32),(0,.24,.4)];L.append(tube(P,[.02,.1,.12,.1,.085],lambda p:mx('#8d7fd0','#d8ccff',ss(.0,.25,p[:,1])),seg=12,k=4))
    q=[];r=[]
    for i in range(40):t=i/39;a=-.6+t*PI*4.6;R=.25*(1-t)**.9+.01;q.append((.09*t-.03,.33+S(a)*R*.95,-.07-K(a)*R));r.append(.135*(1-t)**.85+.015)
    L.append(tube(q,r,lambda p:mx('#38e0d0','#d6fff4',.5+.5*S_(np.arctan2(p[:,1]-.33,p[:,2]+.07)*9)),seg=12,k=2,em=.55))
    for s in(-1,1):L.append(tube([(s*.04,.28,.43),(s*.075,.44,.5)],[.018,.014],'#d8ccff',seg=6,sway=c_(9)));L.append(ball(.036,'#fff2a8',(s*.077,.46,.505),seg=9,em=1,sway=c_(9)))
    fin('h_siput',L,ao=.4,dist=.2)
def kupu():
    L=[tube([(0,0,-.13),(0,.01,0),(0,.015,.1)],[.01,.022,.02],'#2a2433',seg=7)]
    for s in(-1,1):
        L.append(tube([(s*.008,.02,.11),(s*.05,.06,.19)],[.004,.003],'#2a2433',seg=4,k=1))
        for zc,xr,zr,cx in((.085,.15,.125,.155),(-.1,.115,.1,.12)):
            G=[[(s*(cx+xr*q*K(a)+.0*s),.012,zc+zr*q*S(a)+.05*(q*K(a))*(1 if zc>0 else -1)) for a in np.linspace(0,2*PI,17)] for q in(.02,.45,.8,1)];L.append(surf(G,lambda P,zc=zc,cx=cx,xr=xr,zr=zr:mx_(mx('#ffffff','#f4e6d8',P[:,0]*0),hx('#33293c'),ss(.80,.97,np.hypot((np.abs(P[:,0])-cx)/xr,(P[:,2]-zc)/zr*.9))),closed=False,sway=c_(1)))
    fin('h_kupu',L,ao=0)
if __name__=='__main__':
    reset()
    for f in(kepiting,penyu,umang,camar,katak,bangau,kadal,lumba,siput,kupu):f()
    done('h_hewan')
