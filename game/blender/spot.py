# 16 spot baru: semua dipahat sendiri dari bentuk dasar. Depan = +z
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from isle3d import *
STN=lambda c,m=None,f=2.2:(lambda P:mx_(mx(lt(c,-.24),lt(c,.2),np.clip(.5+.8*nz(P,f)+.4*nz(P,f*3.5),0,1)),hx(m or c),ss(.15,.5,nz(P,1.1,2))*(.8 if m else 0)))
BRK=lambda a,b:(lambda P:mx(a,b,np.clip(.5+.5*nz(P*np.array([4,.8,4]),1.6)+.25*S_(np.arctan2(P[:,2],P[:,0])*9+P[:,1]*3),0,1)))
def ring(r,y,n,t,c,cx=0,cz=0,**k):return tube([(cx+r*K(q),y,cz+r*S(q)) for q in np.linspace(0,2*PI,n)],t,c,seg=6,k=1,round_=False,**k)
def bench(w,y,c,z=0):return[box(w,.07,.17,wood(c),(0,y,z+.19*k),b=.02) for k in(-1,0,1)]+[tube([(g*w*.4,0,z),(g*w*.4,y,z)],.07,wood(lt(c,-.2),1,1),seg=7,k=1) for g in(-1,1)]
def lantern(p,c='#ff8a2a',e='#ffe08a',s=1):
    x,y,z=p;return[lathe([(.1*s,-.26*s),(.24*s,-.2*s),(.29*s,0),(.24*s,.2*s),(.1*s,.26*s)],lambda P:mx(c,e,ss(.26*s,0,np.abs(P[:,1]))),seg=12,k=2,loc=p,em=.75),lathe([(.12*s,.24*s),(.12*s,.31*s)],'#2f2a30',seg=8,k=1,loc=p),lathe([(.11*s,-.31*s),(.11*s,-.24*s)],'#2f2a30',seg=8,k=1,loc=p)]
# ===== tebing air terjun: batu bertumpuk mengelilingi kolam, bibir air di tengah belakang =====
def tebing_air(name,r,H,col,moss,seed,deko):
    rg=random.Random(seed);o=[]
    for k,(x,y,z,s,q) in enumerate([(-2.9,.6,-r-1.5,2.5,1.1),(2.9,.5,-r-1.5,2.5,1.05),(0,1.0,-r-2.5,2.7,1.1),(-1.9,2.7,-r-2.0,1.9,1),(1.9,2.9,-r-2.1,1.9,1.05),(-4.9,.1,-r-.2,1.7,.95),(4.9,.2,-r-.2,1.6,1.0)]):o.append(rock(s,col,seed+k,(1,q,.95),(x,y,z),moss,30))
    o.append(rock(1.9,lt(col,-.12),seed+9,(1.05,.8,.9),(0,H-1.35,-r-2.35),moss,24))
    for g in(-1,1):o.append(rock(.85,col,seed+12+g,(1,.95,.9),(g*1.75,H-.25,-r-1.75),moss,18))
    for a in(1.75,2.35,-1.75,-2.35,1.15,-1.15,.72,-.72):o.append(rock(.5+.35*rg.random(),col,seed+20+int(a*9),(1.15,.7,1),((r+.25)*S(a),.0,(r+.25)*K(a)),moss,12))
    fin(name,o+deko(r,H,rg),ao=.6,dist=1.3)
def teratai(r,n,pal,c2='#ff8fb5',em=0):
    o=[]
    for j in range(n):
        a=j*2.399+.5;q=r*(.35+.42*((j*7)%10)/10);x,z=q*S(a),q*K(a)*.8+.6;s=.32+.2*((j*3)%5)/5;m=12;V=[(0,.03,0)]+[(s*K(u),.03+.02*S(u*3),s*S(u)) for u in np.linspace(.25,2*PI-.05,m)];o.append(mk(V,[(0,k,k+1) for k in range(1,m)],pal[j%len(pal)],(x,YW,z),(0,j,0),closed=False,em=em))
        if j%2==0:
            for n_,up in((7,.35),(5,.8)):
                for b in range(n_):b=b*2*PI/n_+up*9;d=np.array([K(b)*K(up),S(up),S(b)*K(up)]);sd=np.array([-S(b),0,K(b)])*.055;p=np.array([x,YW+.06,z]);o.append(mk([p,p+d*.13+sd,p+d*.24,p+d*.13-sd],[(0,1,2,3)],lambda P,p=p:mx('#fff2f6',c2,np.clip((P[:,1]-p[1])/.22,0,1)),closed=False,em=em*1.4))
    return o
YW=-1.3 # muka air dilihat dari dasar model
def foto7():
    def d(r,H,rg):
        o=teratai(r,7,['#4f9a55','#6fb45f','#5fa85a'])
        for g,x,z,h in((-1,-3.6,-r-2.6,4.4),(1,4.0,-r-2.2,5.0)):q=palm(h,g*1.1,3+g);o+=[tf(p,(x,1.9,z)) for p in q]
        for k,(x,y,z,s) in enumerate([(-2.6,3.2,-r-.5,.6),(2.7,3.3,-r-.5,.55),(-4.9,1.55,-r+.3,.6),(5.0,1.5,-r+.2,.55),(-1.7,5.2,-r-2.1,.5),(1.5,5.4,-r-2.4,.5)]):
            o+=leafy(['#4c9a40','#63b04c'][k%2],(x,y,z),s,k+5,42,.26)
            for m in range(4):a=m*1.6;o+=flower((x+s*.8*K(a),y+s*.5,z+s*.8*S(a)),['#ff6f9a','#ffe06a','#ffffff'][(m+k)%3],1.7)
        return o
    tebing_air('foto7',6.2,5.4,'#a89c86','#6fae58',101,d)
def foto8():
    def d(r,H,rg):
        o=teratai(r,8,['#3f7f4a','#5f9f63','#4d8a58'],'#ffb0cc')
        for k,(x,z,h) in enumerate([(-4.6,-r-1.6,5.2),(-5.2,-r-1.0,4.4),(-4.2,-r-2.4,6.0),(4.7,-r-1.7,5.6),(5.3,-r-1.1,4.6),(4.3,-r-2.6,6.2)]):
            o.append(tube([(x,.8,z),(x+.1,h*.6,z),(x+.35*(1 if x>0 else -1),h+1,z)],.085,lambda P:mx('#86b356','#4f7a34',np.exp(-(((P[:,1]*1.7)%1-.5)/.1)**2)),seg=8,k=6,sway=lambda P:.25*ss(2,6,P[:,1])))
            o+=leafy('#6aa04c',(x+.35*(1 if x>0 else -1),h+1,z),.55,k+30,34,.34,sway=.4)
        for g in(-1,1):
            x,z=g*(r-.2),1.7;o+=[lathe([(0,-.4),(.42,-.38),(.36,.0),(.17,.12),(.15,.75),(.42,.86),(.42,.96),(.3,1.0),(.3,1.42),(.62,1.5),(.3,1.8),(.08,1.95),(0,2.05)],STN('#8b938e','#5f9160'),seg=12,k=1,loc=(x,0,z)),ball((.2,.17,.2),'#ffd98a',(x,1.2,z),seg=10,em=1)]
        for k,(x,y,z,s) in enumerate([(-2.7,3.3,-r-.6,.5),(2.6,3.4,-r-.6,.5),(0,6.6,-r-2.9,.7)]):o+=leafy('#4d8a4a',(x,y,z),s,k+60,38,.24)
        return o
    tebing_air('foto8',6.4,6.4,'#737d79','#4f8a55',121,d)
def foto16():
    def d(r,H,rg):
        o=[]
        for k,(x,y,z,h,s,c) in enumerate([(-3.2,2.4,-r-.7,2.2,.42,'#5dffe1'),(-2.6,2.9,-r-1.0,1.3,.28,'#a77bff'),(3.3,2.4,-r-.7,2.5,.45,'#a77bff'),(2.6,3.0,-r-.9,1.4,.28,'#ff7ad9'),(-5.4,1.1,-r+.4,1.5,.32,'#ff7ad9'),(5.5,1.0,-r+.4,1.7,.34,'#5dffe1'),(0,5.6,-r-2.8,2.6,.45,'#8fe8ff'),(-1.3,5.2,-r-2.5,1.4,.3,'#ffe98a'),(1.2,5.3,-r-2.6,1.6,.3,'#5dffe1')]):
            G=[[(q*s*K(a)+x+.14*x/abs(x or 1)*y_*h,y+y_*h,z+q*s*S(a)) for a in np.arange(6)*PI/3+k] for y_,q in((-.2,.8),(.15,1),(.72,.85),(1,.03))];o.append(surf(G,lambda P,c=c,y=y,h=h:mx(lt(c,-.4),lt(c,.5),ss(y,y+h,P[:,1])),cv=True,cap=True,em=.5))
        for j in range(26):a=rg.random()*6.28;q=r*(.25+.6*rg.random());o.append(ball((.09,.04,.09),['#8ffff0','#ffe98a','#ff9ae6'][j%3],(q*S(a),YW+.04,q*K(a)),seg=6,em=1))
        return o+teratai(r,6,['#3f86a0','#5a78c8','#4aa0a8'],'#a8f4ff',.35)
    tebing_air('foto16',6.2,5.6,'#5a5fae','#5a86d8',141,d)
# ===== tebing lahar: lahar mengalir ke kolam di depannya =====
def foto12():
    o=[rock(s,'#3c2f37',160+k,(1,q,.95),(x,y,z),None,30) for k,(x,y,z,s,q) in enumerate([(-2.5,.5,-1.0,2.3,1.1),(2.5,.6,-1.0,2.3,1.05),(0,1.2,-1.7,2.5,1.15),(-1.7,2.7,-1.4,1.7,1),(1.7,2.9,-1.5,1.7,1),(-3.9,.1,0,1.3,.9),(3.9,.1,0,1.3,.9)])]
    lv=lambda P:mx('#ff4a12','#ffd25a',np.clip(.45+.9*nz(P*np.array([2.2,.7,1.5]),1.5),0,1))
    G=[]
    for t in np.linspace(0,1,22):
        y=4.55-4.4*t**1.15;z=-.9+1.55*(1-(1-t)**2.2);w=.75+.55*t+.12*S(t*13);G.append([(u*w+.1*S(t*9),y+.12*(1-u*u),z+.25*(1-u*u)) for u in np.linspace(-1,1,7)])
    o.append(surf(G,lv,closed=False,em=1));o.append(rock(1.4,'#3c2f37',171,(1.1,.8,.9),(0,4.55,-1.75),None,22))
    A=40;G=[[(q*2.05*K(a)*(1+.07*S(a*3)),.16+.03*S(a*5)*q,1.75+q*1.75*S(a)*(1+.07*S(a*4))) for a in np.linspace(0,2*PI,A,endpoint=False)] for q in(.02,.3,.6,.85,1)];o.append(surf(G,lambda P:mx_(lv(P),hx('#4a2a28'),ss(.25,.5,nz(P,1.6,8))*.75),cv=True,closed=False,em=lambda P:1-.9*ss(.25,.5,nz(P,1.6,8))))
    for k in range(17):a=k*2*PI/17;o.append(rock(.42+.16*(k%3),'#40323a',180+k,(1.15,.75,1),(2.2*K(a),.08,1.75+1.95*S(a)),None,12))
    for g in(-1,1):
        for k in range(5):h=[2.2,1.5,2.8,1.1,1.8][k];x,z=g*(3.1+.42*k%1.6+k*.22),.9+.45*(k%3);G=[[(x+.26*q*K(a),y*h-.1,z+.26*q*S(a)) for a in np.arange(6)*PI/3] for y,q in((0,1),(.95,.95),(1,.8))];o.append(surf(G,lambda P,h=h:mx('#241c22','#6a565c',np.clip(ss(0,h,P[:,1])*.7+.3*nz(P,3),0,1)),cv=True,cap=True))
    fin('foto12',o,ao=.6,dist=1.1,ground=-.1)
# ===== mercusuar karang =====
def foto4():
    def stripe(P):
        a=np.arctan2(P[:,2],P[:,0]);k=((P[:,1]*.42+a/(2*PI))%1);return mx_(np.tile(hx('#fbf4e4'),(len(P),1)),hx('#e8674a'),ss(.0,.03,k)*ss(.5,.47,k))*(.93+.07*nz(P,5))[:,None]
    G=[[(r*K(a),y,r*S(a)) for a in np.linspace(0,2*PI,36,endpoint=False)] for r,y in [(1.75-.085*y-(.0),y) for y in np.linspace(.5,8.2,54)]]
    o=[surf(G,stripe,cv=True,cap=True),lathe([(0,-.2),(2.45,-.2),(2.5,.2),(2.3,.42),(2.0,.5),(0,.52)],STN('#b5ab98','#8a9a78'),seg=30,k=1)]
    o+=[lathe([(0,8.1),(1.2,8.12),(1.75,8.35),(1.78,8.5),(0,8.5)],'#3d4f66',seg=28,k=1),lathe([(.86,8.5),(.86,9.0),(.9,9.02),(.9,9.08)],'#fbf4e4',seg=22,k=1),lathe([(0,9.05),(.4,9.06),(.5,9.4),(.4,9.95),(0,10.0)],'#fff0b0',seg=16,k=2,em=1),lathe([(1.25,10.05),(1.28,10.15),(.85,10.6),(.2,11.0),(.08,11.3),(0,11.35)],lambda P:mx('#c94a35','#f08a64',ss(10,11.2,P[:,1])),seg=26,k=2),ball(.14,'#ffd257',(0,11.42,0),seg=10)]
    for k in range(8):a=k*PI/4;o.append(tube([(.88*K(a),9.05,.88*S(a)),(.88*K(a),10.1,.88*S(a))],.035,'#3d4f66',seg=5,k=1))
    for k in range(14):a=k*2*PI/14;o.append(tube([(1.62*K(a),8.5,1.62*S(a)),(1.62*K(a),9.15,1.62*S(a))],.028,'#fbf4e4',seg=5,k=1))
    o+=[ring(1.62,9.15,37,.038,'#fbf4e4'),ring(1.62,8.84,37,.025,'#fbf4e4')]
    o+=[box(.95,1.75,.2,wood('#3f7f8c',1,1),(0,1.35,1.62),(-.085,0,0),b=.05),box(1.25,.16,.34,'#fbf4e4',(0,2.32,1.58),b=.04),ball(.055,'#ffd257',(.3,1.35,1.76),seg=7),box(1.5,.18,.7,STN('#b5ab98'),(0,.42,2.2),b=.05)]
    for a,y in((.9,4.2),(2.2,4.2),(PI/2,5.9)):R=1.75-.085*y;x,z=R*K(a),R*S(a);o+=[ball((.24,.32,.12),'#ffe9a0',(x*1.0,y,z*1.0),(0,PI/2-a,0),seg=12,em=.55),tube([(x*1.03+.27*K(q)*S(a),y+.36*S(q),z*1.03-.27*K(q)*K(a)) for q in np.linspace(0,2*PI,17)],.045,'#3d4f66',seg=5,k=1,round_=False)]
    for k in range(9):a=.95+k*.6;o.append(rock(.5+.25*(k%3),'#a89c86',200+k,(1.15,.75,1),(2.5*K(a+PI*.35),.05,2.5*S(a+PI*.35)),'#7db868',14)) if S(a+PI*.35)<.8 else None
    for g in(-1,1):
        o+=leafy('#5fae4c',(g*1.85,.45,1.75),.42,210+g,46,.22)
        for m in range(5):a=m*1.25;o+=flower((g*1.85+.35*K(a),.75,1.75+.35*S(a)),['#ff6f9a','#ffe06a','#ffffff'][m%3],1.6)
    # pelampung penyelamat
    o.append(tf(tube([(.34*K(q),.34*S(q),0) for q in np.linspace(0,2*PI,25)],.1,lambda P:mx_(np.tile(hx('#fffaf0'),(len(P),1)),hx('#ff6a4a'),(np.sin(np.arctan2(P[:,1],P[:,0])*4)>0)*1.),seg=8,k=1,round_=False),(1.08,1.55,1.24),(0,.72,0)))
    fin('foto4',o,ao=.55,dist=1.2,ground=0)
# ===== ayunan pantai =====
def foto5():
    w='#a5763c';o=[]
    for g in(-1,1):
        o+=[tube([(g*1.75,-.2,-.75),(g*1.62,1.9,-.1),(g*1.55,3.5,0)],[.12,.1,.09],BRK('#6b4a2c','#c49358'),seg=9),tube([(g*1.75,-.2,.75),(g*1.62,1.9,.1),(g*1.55,3.5,0)],[.12,.1,.09],BRK('#6b4a2c','#c49358'),seg=9)]
        for q in range(5):o.append(ring(.13,3.28+.05*q,13,.03,'#efdcb0',cx=g*1.55))
        o.append(tube([(g*.55,3.45,0),(g*.55,2.1,.02),(g*.55,.78,.02)],.028,'#efdcb0',seg=6,k=2))
        o+=leafy('#4f9a48',(g*1.5,3.45,.05),.34,230+g,50,.24)
        for m in range(6):a=m*1.05;o+=flower((g*1.5+.34*K(a),3.5+.2*S(a*2),.05+.36*S(a)),['#ff6f9a','#ffffff','#ffb23d'][m%3],1.9)
        o+=[rock(.4,'#b5b0a4',233+g,(1.2,.7,1),(g*1.95,.02,.15),'#7db868',14)]
    o+=[tube([(-1.95,3.5,0),(0,3.58,0),(1.95,3.5,0)],[.11,.12,.11],BRK('#6b4a2c','#c49358'),seg=9)]+[box(1.45,.08,.46,wood('#d3a05c'),(0,.76,.02),b=.03)]
    for k in range(9):
        x=-1.2+.3*k;y=3.4-.5*(1-((k-4)/4)**2)*.6;o+=flower((x,y,.1),['#ff6f9a','#ffe06a','#ffffff','#ff8f6a'][k%4],1.7)
    o.append(tube([(x,3.42-.3*(1-(x/1.3)**2),.06) for x in np.linspace(-1.3,1.3,11)],.035,'#5fa34c',seg=5))
    for x,z,s,c in((-1.0,1.05,1,'#ff9a7a'),(1.15,.95,.8,'#ffd98a')):o.append(lathe([(0,0),(.2*s,.02),(.16*s,.12*s),(.09*s,.2*s),(0,.3*s)],c,seg=9,k=2,loc=(x,0,z)))
    fin('foto5',o,ao=.55,dist=.7,ground=0)
# ===== saung bambu =====
def foto6():
    bm=lambda P:mx('#d8b45c','#9a7a34',np.exp(-(((np.abs(P).max(1)*1.9)%1-.5)/.1)**2));o=[]
    for k in range(13):o.append(box(3.7,.09,.2,wood(lt('#c9995a',.06*(k%3)-.05),1,0),(0,.62,-1.3+.215*k),b=.02))
    for x in(-1.7,1.7):
        for z in(-1.2,1.2):o+=[tube([(x,-.2,z),(x,1.6,z),(x*.96,3.0,z*.96)],.1,bm,seg=9,k=5),lathe([(0,-.1),(.26,-.08),(.24,.16),(0,.18)],'#8d877a',seg=10,k=1,loc=(x,0,z))]
        o+=[tube([(x,.98+.0,-1.2),(x,.98,1.2)],.05,bm,seg=7,k=4),tube([(x,1.3,-1.2),(x,1.3,1.2)],.05,bm,seg=7,k=4)]+[tube([(x,.62,z),(x,1.3,z)],.035,bm,seg=6,k=1) for z in(-.8,-.4,0,.4,.8)]
    for y in(.98,1.3):o.append(tube([(-1.7,y,-1.2),(1.7,y,-1.2)],.05,bm,seg=7,k=5))
    o+=[tube([(x,.62,-1.2),(x,1.3,-1.2)],.035,bm,seg=6,k=1) for x in np.linspace(-1.3,1.3,7)]
    R=thatch(3.0,2.75,.2,4.7,14,5);o+=[tf(q,sc=(1,1,.82)) for q in R]+[lathe([(.25,4.6),(.3,4.74),(.12,4.95),(0,5.1)],'#a5763c',seg=10)]
    o+=[box(1.5,.07,.8,wood('#a5764a'),(0,1.05,-.45),b=.03)]+[tube([(g*.6,.65,-.45),(g*.6,1.02,-.45)],.05,'#8f643a',seg=6,k=1) for g in(-1,1)]+[ball((.15,.17,.15),'#6fae4a',(.35,1.25,-.45),seg=10),ball((.15,.17,.15),'#6b4627',(.02,1.24,-.5),seg=10),ball(.1,'#ff8a3a',(-.35,1.18,-.4),seg=8)]
    for g,c in((-1,'#ff7f6a'),(1,'#4ac8c0')):o.append(ball((.42,.13,.34),c,(g*1.1,.76,.35),seg=12))
    for k in range(3):o.append(box(1.3,.1,.34,wood('#a5764a'),(0,.14+.17*k,2.05-.27*k),b=.02))
    for x in(-.9,.9):o+=lantern((x,2.35,1.15),'#ff9a4a','#fff0b0',.8)+[tube([(x,2.55,1.15),(x,2.9,1.15)],.012,'#5b3f22',seg=4,k=1)]
    for g in(-1,1):
        o+=leafy('#5fae4c',(g*2.15,.3,1.2),.42,250+g,46,.24)
        for m in range(4):a=m*1.6;o+=flower((g*2.15+.36*K(a),.55,1.2+.36*S(a)),['#ffe06a','#ff6f9a'][m%2],1.6)
    fin('foto6',o,ao=.6,dist=1.0,ground=0)
# ===== lorong lentera =====
def foto9():
    rd=lambda P:mx('#7d2620','#cc4a38',np.clip(.5+.5*nz(P,2),0,1));o=[]
    for j,z in enumerate((-3.6,-1.2,1.2,3.6)):
        for g in(-1,1):o+=[tube([(g*1.5,-.2,z),(g*1.46,1.7,z),(g*1.4,3.3,z)],[.13,.115,.105],rd,seg=9,k=2),lathe([(0,-.1),(.27,-.08),(.26,.18),(.18,.24),(0,.24)],'#2f2a30',seg=10,k=1,loc=(g*1.5,0,z))]
        o+=[tube([(x,3.32+.16*(abs(x)/1.95)**2.2,z) for x in np.linspace(-1.95,1.95,9)],.1,'#2f2a30',seg=7,k=1),tube([(-1.45,2.86,z),(1.45,2.86,z)],.06,rd,seg=6,k=1)]
        for g in(-1,1):o+=lantern((g*1.78,2.72,z),['#ff7a3a','#ffb84a','#ff5f5a','#ff9a4a'][j],'#fff0b0',1.05)+[tube([(g*1.78,2.95,z),(g*1.78,3.4,z)],.012,'#2f2a30',seg=4,k=1)]
        o+=lantern((0,2.42,z),['#ffd98a','#ff7a3a','#ffd98a','#ff7a3a'][j],'#fff6d0',.85)
    for g in(-1,1):o.append(tube([(g*1.44,3.12+.0-.28*S(((z+3.6)/2.4%1)*PI),z) for z in np.linspace(-3.6,3.6,25)],.022,'#d9c79a',seg=5,k=1))
    rg=random.Random(4)
    for j in range(15):o.append(ball((.5+.12*rg.random(),.07,.27),STN(['#7f8580','#8f9590','#737a76'][j%3],'#5f9160'),((rg.random()-.5)*.25,.0,-4.2+.6*j),(0,(rg.random()-.5)*.3,0),seg=10))
    for g in(-1,1):
        for z in(-2.4,0,2.4):o+=leafy(['#4d8a4a','#5f9f5a'][int(z)%2],(g*1.75,.18,z),.36,int(270+z*3+g),34,.22)
    fin('foto9',o,ao=.55,dist=.8,ground=0)
# ===== pondok teh =====
def foto10():
    dk=wood('#5a3f2c',1,1);o=[lathe([(0,-.1),(2.55,-.1),(2.55,.32),(2.45,.4),(0,.4)],STN('#8b938e','#5f9160'),seg=6,k=1)];o.append(lathe([(0,.4),(2.2,.4),(2.2,.52),(0,.52)],wood('#b08a5c'),seg=6,k=1))
    for k in range(6):
        a=k*PI/3;x,z=2.0*K(a),2.0*S(a);o+=[tube([(x,.4,z),(x,3.0,z)],.11,dk,seg=9,k=2)]
        b=a+PI/3;x1,z1=2.0*K(b),2.0*S(b);o.append(tube([(x,2.78,z),(x1,2.78,z1)],.07,dk,seg=6,k=1))
        if k!=1:
            for y in(.9,1.2):o.append(tube([(x,y,z),(x1,y,z1)],.04,'#a8342a',seg=6,k=1))
            for t in(.25,.5,.75):o.append(tube([(x+(x1-x)*t,.5,z+(z1-z)*t),(x+(x1-x)*t,1.2,z+(z1-z)*t)],.03,'#a8342a',seg=5,k=1))
    # atap segi enam dua tingkat dengan ujung melengkung ke atas
    for r0,y0,r1,y1,up in((3.1,2.95,1.15,4.0,.42),(1.75,4.25,.12,5.5,.3)):
        n=48;G=[]
        for t in np.linspace(0,1,9):
            R=[]
            for q in range(n):a=q/n*2*PI;c=abs(((a/(PI/3))%1)-0);c=min(c,1-c)*2;hexr=K(PI/6)/K(((a+0)%(PI/3))-PI/6);r=(r0+(r1-r0)*t**.72)*hexr;R.append((r*K(a),y0+(y1-y0)*t**1.35+up*(1-c)**3*(1-t)**2,r*S(a)))
            G.append(R)
        o.append(surf(G,lambda P,y0=y0,y1=y1:mx(mx('#2f4f52','#5f8f86',.35),'#86b8a6',np.clip(.5*ss(y0,y1,P[:,1])+.3+.35*S_(np.arctan2(P[:,2],P[:,0])*36)+.2*nz(P,3),0,1)),cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.09))]))
        for k in range(6):a=k*PI/3;o.append(tube([((r0+(r1-r0)*t**.72+.02)*K(a),y0+(y1-y0)*t**1.35+up*(1-t)**2+.06,(r0+(r1-r0)*t**.72+.02)*S(a)) for t in np.linspace(0,1,7)],.055,'#263f42',seg=6,k=1))
    o+=[lathe([(1.1,3.9),(1.12,4.3)],'#f2e4c4',seg=6,k=1,em=.25),lathe([(.12,5.4),(.24,5.55),(.12,5.75),(.05,6.1),(0,6.15)],'#ffcf5a',seg=12)]
    for k in(1,2,0,3):a=k*PI/3;o+=lantern((2.95*K(a),2.75,2.95*S(a)),'#ff7a3a','#ffe9a0',.75)
    o+=[lathe([(0,.52),(.12,.52),(.14,.82),(.85,.86),(.85,.94),(0,.94)],wood('#8f643a'),seg=22,k=1),lathe([(0,.94),(.2,.95),(.27,1.1),(.2,1.26),(.07,1.3),(.05,1.36),(0,1.37)],'#4f8f86',seg=14,k=2),tube([(.2,1.06,0),(.36,1.14,0),(.42,1.24,0)],[.05,.035,.025],'#4f8f86',seg=6),tube([(-.12,1.28,0),(0,1.5,0),(.12,1.28,0)],.02,'#8f643a',seg=5)]
    for a in(.6,2.3,4.2):o+=[lathe([(.0,.94),(.07,.95),(.09,1.05),(.0,1.03)],'#fff4e2',seg=9,k=1,loc=(.55*K(a),0,.55*S(a))),ball((.32,.1,.32),['#c94a4a','#4f8f86','#d8a24a'][int(a)%3],(1.25*K(a),.6,1.25*S(a)),seg=12)]
    for k in range(2):o.append(box(1.5,.2,.45,STN('#8b938e'),(0,.03+.17*(1-k),2.45+.4*k),b=.04))
    fin('foto10',o,ao=.6,dist=1.1,ground=0)
# ===== pohon merah muda =====
def foto11():
    c=BRK('#3b2a2a','#7a5a50');rg=random.Random(8);o=[tube([(0,-.2,-.5),(.3,.8,-.5),(.1,1.9,-.45),(-.35,2.9,-.5),(-.2,3.8,-.5)],[.62,.44,.36,.28,.18],c,seg=13,k=5)]
    for a in np.arange(7)*.9:o.append(tube([(.35*K(a),.4,-.5+.35*S(a)),(.8*K(a),.1,-.5+.8*S(a)),(1.4*K(a+.2),-.1,-.5+1.4*S(a+.2))],[.2,.14,.03],c,seg=7))
    T=[(1.9,3.7,-.2),(-2.1,3.9,-.9),(.4,4.0,-2.2),(-.8,4.1,1.1),(1.2,4.8,-1.2),(-.9,5.2,-.9),(2.7,3.1,.4),(-2.9,3.2,.1)]
    for k,(x,y,z) in enumerate(T):o.append(tube([(-.05,2.0+.12*k,-.5),(x*.5,y*.78,-.5+(z+.5)*.5),(x,y,z)],[.18,.11,.05],c,seg=7,k=4))
    P=['#ffbcd6','#ffa6c8','#ffd3e4','#ffb0cf']
    for k,(x,y,z) in enumerate(T+[(0,5.3,.2),(.9,4.3,.9),(-1.7,4.7,.4),(1.9,4.4,-1.0)]):o+=leafy(P[k%4],(x,y+.25,z),.95+.25*rg.random(),290+k,120,.24,sway=.3,seg=12,em=.22)
    for j in range(46):a=rg.random()*6.28;q=1+3*rg.random();o.append(mk([(-.07,0,0),(0,0,-.045),(.07,0,0),(0,0,.045)],[(0,1,2,3)],P[j%4],(q*K(a),.1,q*S(a)*.9),(0,j,0),closed=False))
    o+=bench(1.7,.5,'#a5764a',.75)+[rock(.5,'#7f8985',310,(1.2,.7,1),(-1.9,.05,.5),'#5f9a5c',16),rock(.38,'#7f8985',311,(1.2,.7,1),(1.95,.02,.8),'#5f9a5c',14)]
    fin('foto11',o,ao=.5,dist=1.0,ground=0)
# ===== lorong tulang: rusuk makhluk purba yang membatu =====
def foto13():
    bn=lambda P:mx_(mx('#a3907a','#efe3c8',np.clip(.55+.7*nz(P,1.4)+.3*nz(P,6),0,1)),hx('#6d5159'),ss(.9,.0,P[:,1])*.6);o=[]
    for j,z in enumerate((-4,-2.4,-.8,.8,2.4)):
        s=[.8,.95,1.05,1.0,.9][j]
        for g in(-1,1):o.append(tube([(0,3.6*s,z-.15),(g*1.15,3.45*s,z-.05),(g*2.05,2.2*s,z+.1),(g*2.05,.9,z+.18),(g*1.6,-.25,z+.3)],[.17,.17,.15,.13,.06],bn,seg=8,k=4))
        o.append(ball((.32,.3,.42),bn,(0,3.72*s,z-.15),seg=11));o.append(tube([(0,3.9*s,z-.2),(0,4.45*s,z-.45)],[.13,.03],bn,seg=6))
    o.append(tube([(0,2.4,-5.6),(0,2.95,-4.4),(0,3.75,-1.2),(0,3.5,2.0),(0,2.7,3.5)],[.1,.17,.2,.2,.18],bn,seg=8))
    # tengkorak rebah di samping pintu masuk
    H=fuse([ball((.8,.6,1.0),bn,(0,.75,0),seg=18),ball((.55,.36,1.0),bn,(0,.58,1.05),seg=16),ball((.32,.25,.45),bn,(0,.62,1.8),seg=12),ball((.35,.3,.35),bn,(.62,.85,.1),seg=10),ball((.35,.3,.35),bn,(-.62,.85,.1),seg=10)],.06,4,900)
    q=[H]+[ball((.2,.2,.22),'#241a20',(g*.52,.88,.62),seg=10) for g in(-1,1)]+[ball((.07,.06,.09),'#241a20',(g*.14,.78,1.98),seg=6) for g in(-1,1)]+[tube([(g*.45,1.2,-.35),(g*.8,1.7,-.9),(g*.75,2.1,-1.6)],[.17,.11,.02],bn,seg=8) for g in(-1,1)]+[tube([(g*.38,.42,.75+.22*k),(g*.4,.14,.78+.22*k)],[.06,.01],bn,seg=5,k=1) for g in(-1,1) for k in range(5)]
    o.append(tf(join(q),(2.75,-.1,3.0),(0,-.55,0),1.0))
    for k in range(9):a=k*1.7;o.append(rock(.35+.2*(k%3),'#40323a',330+k,(1.2,.7,1),((2.5+.4*(k%2))*(-1)**k,.0,-4.4+k*.95),None,12)) if not(k%2==0 and k>6) else None
    for k in range(6):o.append(ball((.13,.05,.2),'#ff8a2a',(1.15*(-1)**k,.05,-3.6+1.15*k),seg=7,em=1))
    fin('foto13',o,ao=.6,dist=.9,ground=0)
# ===== kursi obsidian =====
def foto14():
    ob=lambda P:mx('#191520','#5b4c68',np.clip(.35+.8*nz(P,1.8)+.12*P[:,1],0,1));o=[]
    def sh_(x,z,h,r,tx,tz,k):G=[[(x+tx*y+r*q*K(a),h*y-.15,z+tz*y+r*q*S(a)) for a in np.arange(5)*2*PI/5+k] for y,q in((0,1),(.55,.86),(.86,.5),(1,.02))];o.append(surf(G,ob,cv=True,cap=True,mods=[('BEVEL',dict(width=.03,segments=1,limit_method='ANGLE'))]))
    for k,(x,z,h,r,tx) in enumerate([(0,-.95,4.6,.62,0),(-.62,-.9,3.9,.5,-.25),(.62,-.9,4.0,.5,.25),(-1.15,-.75,3.0,.44,-.45),(1.15,-.75,3.1,.44,.45),(-1.6,-.5,2.1,.38,-.6),(1.6,-.5,2.2,.38,.6),(-2.0,-.2,1.3,.33,-.6),(2.0,-.2,1.4,.33,.6)]):sh_(x,z,h,r,tx,-.25,k)
    o+=[box(1.9,.72,1.35,ob,(0,.32,-.05),b=.1),box(1.5,.08,1.05,'#8a2a2a',(0,.71,.05),b=.04)]+[box(.34,.6,1.25,ob,(g*.98,.92,-.05),b=.08) for g in(-1,1)]+[ball((.2,.17,.2),'#ff7a24',(g*.98,1.3,.5),seg=10,em=1) for g in(-1,1)]
    for a in np.linspace(-1.0,1.0,9):o.append(ball((.07,.13,.05),'#ff8a2a',(.8*S(a),1.45+.75*K(a),-.42),seg=6,em=1))
    for k in range(3):o.append(lathe([(0,-.1),(1.6+.35*k,-.1),(1.6+.35*k,.16-.07*k),(1.52+.35*k,.2-.07*k),(0,.2-.07*k)],STN('#3c2f3a'),seg=22,k=1,loc=(0,0,.45+.15*k)))
    for g in(-1,1):o+=[lathe([(0,0),(.32,.0),(.2,.2),(.14,.9),(.34,1.12),(.4,1.3),(.32,1.32),(0,1.2)],STN('#33262f'),seg=12,k=2,loc=(g*2.05,0,1.35)),ball((.27,.15,.27),'#ff7a24',(g*2.05,1.3,1.35),seg=10,em=1),lathe([(.2,1.3),(.2,1.45),(.1,1.72),(0,2.0)],lambda P:mx('#ffe98a','#ff7a2a',ss(1.35,1.95,P[:,1])),seg=8,k=2,loc=(g*2.05,0,1.35),em=1,sway=.14)]
    fin('foto14',o,ao=.55,dist=.7,ground=0,sharp=30)
# ===== kolam air panas =====
def foto15():
    r=5.4;rg=random.Random(5);o=[]
    for k in range(27):
        a=.42+k*(2*PI-.84)/26;s=.55+.4*rg.random();o.append(rock(s,['#4a3b43','#5b4a50','#3f3139'][k%3],350+k,(1.2,.72,1.05),((r+.35)*S(a),.0,(r+.35)*K(a)),None,14))
    for g in(-1,1):o.append(lathe([(0,-.2),(.5,-.2),(.52,.2),(.44,.28),(0,.3)],STN('#8a7a78'),seg=12,k=1,loc=(g*1.75,0,r+.55)))
    # pagar bambu melengkung di belakang
    for k in range(25):a=PI-1.0+k*2.0/24;x,z=(r+1.5)*S(a),(r+1.5)*K(a);o.append(tube([(x,-.2,z),(x,2.05+.12*(k%2),z)],.13,lambda P:mx('#c9a45c','#8f6d34',np.exp(-(((P[:,1]*1.5)%1-.5)/.1)**2)),seg=7,k=4))
    for y in(.7,1.6):o.append(tube([((r+1.33)*S(a),y,(r+1.33)*K(a)) for a in np.linspace(PI-1.02,PI+1.02,17)],.05,'#5b3f22',seg=5,k=1))
    for g in(-1,1):
        x,z=g*(r+.55),1.9;o+=[lathe([(0,-.2),(.45,-.18),(.38,.12),(.18,.24),(.16,.85),(.45,.96),(.45,1.06),(.32,1.1),(.32,1.52),(.66,1.6),(.32,1.92),(.08,2.06),(0,2.15)],STN('#6d5c60'),seg=6,k=1,loc=(x,0,z)),ball((.21,.18,.21),'#ffb04a',(x,1.31,z),seg=10,em=1)]
    # pancuran bambu dan ember kayu
    o+=[tube([(-3.2,1.55,-r-.6),(-2.7,1.35,-r+.6)],.13,'#c9a45c',seg=9,k=2),tube([(-3.05,-.2,-r-.3),(-3.05,1.4,-r-.3)],.09,'#8f6d34',seg=7,k=1),tube([(-2.68,1.28,-r+.68),(-2.62,.4,-r+.95),(-2.6,-1.2,-r+1.05)],[.06,.09,.13],'#d8f4f4',seg=7,em=.3)]
    for x,z,s in((2.75,r+.4,1),(3.3,r-.0,.8)):o+=[lathe([(0,.0),(.28*s,.0),(.34*s,.42*s),(.3*s,.42*s),(.26*s,.1),(0,.1)],wood('#c9995a',1,1),seg=14,k=1,loc=(x,.1,z)),ring(.32*s,.3*s+.1,19,.02,'#6b4a2c',x,z)]
    o+=[ball((.3,.24,.3),lambda P:mx('#ff9a3a','#ffc06a',ss(-.2,.2,P[:,1])),(1.6,YW+.14,-1.0),seg=12),ball((.2,.16,.2),'#ffb04a',(-1.3,YW+.1,.4),seg=10),ball((.22,.18,.22),'#ff9a3a',(.4,YW+.12,2.0),seg=10)]
    for k in range(6):a=k*1.05+.3;o.append(ball((.14,.05,.14),'#ff8a2a',((r+1.0)*S(a),.06,(r+1.0)*K(a)),seg=6,em=1)) if abs(S(a))>.4 else None
    fin('foto15',o,ao=.55,dist=.9)
# ===== teropong bintang =====
def foto17():
    o=[lathe([(0,-.1),(2.4,-.1),(2.45,.18),(2.2,.24),(2.2,.46),(1.95,.52),(0,.52)],lambda P:mx_(mx('#454a92','#7c86d8',np.clip(.5+.8*nz(P,1.8),0,1)),hx('#a8f4ff'),(np.abs(np.hypot(P[:,0],P[:,2])-1.72)<.05)*(P[:,1]>.5)*.9),seg=40,k=1)]
    for k in range(12):a=k*PI/6;o.append(ball((.07,.05,.07),'#ffe98a' if k%3 else '#ffffff',(1.4*K(a),.54,1.4*S(a)),seg=6,em=1))
    br=lambda P:mx('#8a5a2a','#ffd98a',np.clip(.5+.6*nz(P,2)+.25*P[:,1]*.2,0,1));o+=[lathe([(0,.5),(.62,.52),(.5,.7),(.24,.9),(.2,1.6),(.34,1.75),(.3,1.9),(0,1.92)],br,seg=18,k=2)]
    for g in(-1,1):o+=[tube([(g*.18,1.75,0),(g*.5,2.0,0),(g*.52,2.5,0),(g*.5,2.8,0)],[.09,.1,.09,.08],br,seg=8),ball(.15,'#ffd98a',(g*.55,2.6,0),seg=10)]
    # tabung diarahkan ke langit, badan nila bertabur bintang
    def tb(P):k=mx('#2c3178','#5a63c8',ss(-1.5,1.8,P[:,1]));return mx_(k,hx('#ffe98a'),(np.abs((P[:,1]*1.35)%1-.5)<.05)*1.)
    q=[lathe([(0,-1.75),(.17,-1.75),(.18,-1.4),(.27,-1.35),(.28,-.4),(.38,-.35),(.4,.8),(.5,.85),(.52,1.9),(.6,1.95),(.6,2.15),(.5,2.16),(.46,2.0),(0,1.98)],tb,seg=22,k=1),ball((.45,.08,.45),'#a8f4ff',(0,2.02,0),seg=14,em=.7),tube([(.42,-.6,0),(.45,.3,0)],.06,br,seg=7,k=1),lathe([(0,-1.95),(.11,-1.93),(.13,-1.72)],'#2f2a30',seg=10,k=1)]
    o.append(tf(join(q),(0,2.62,0),(-.62,0,.0)))
    for r,a,b,c in((1.25,.3,.2,'#ffe9a0'),(1.55,-.35,-.4,'#c9b0ff')):o.append(tf(ring(r,0,49,.04,c,em=.5),(0,2.62,0),(a+PI/2,b,0)))
    for k in range(3):o.append(box(1.7,.16,.42,STN('#6a72c8'),(0,.36-.15*k,2.3+.3*k),b=.04))
    for g in(-1,1):o+=[rock(.5,'#4d529a',380+g,(1.2,.7,1),(g*2.4,.05,.9),'#6a78d8',14),ball((.2,.2,.2),'#8ffff0',(g*1.95,.75,.95),seg=10,em=.9),lathe([(0,.5),(.2,.52),(.12,.62),(0,.62)],'#ffd98a',seg=9,k=1,loc=(g*1.95,0,.95))]
    fin('foto17',o,ao=.5,dist=.9,ground=0)
# ===== gerbang cahaya =====
def foto18():
    st=lambda P:mx_(mx('#454a92','#8a94e0',np.clip(.5+.8*nz(P,1.7)+.3*nz(P,6),0,1)),hx('#8ffff0'),(np.abs((np.arctan2(P[:,1]-2.55,P[:,0])*4.5/PI*2)%1-.5)<.09)*(P[:,2]>.18)*.95);o=[]
    n=64;G=[]
    for k in range(n):a=k/n*2*PI;c=.36+.05*(k%8<4);G.append([((2.3+c*u)*K(a),2.55+(2.3+c*u)*S(a),v*.32) for u,v in((-1,-1),(1,-1),(1.1,0),(1,1),(-1,1),(-1.05,0))])
    o.append(surf(G,st,cu=True,cv=True,em=lambda P:.75*(np.abs((np.arctan2(P[:,1]-2.55,P[:,0])*4.5/PI*2)%1-.5)<.09)*(P[:,2]>.18)))
    o.append(tf(ring(1.93,0,65,.05,'#c8fff6',em=1),(0,2.55,0),(PI/2,0,0)))
    for k in range(5):
        a=PI/2+(k-2)*.42;s=.24+.1*(k==2);x,y=2.95*K(a),2.55+2.95*S(a);q=[(s*(1 if m%2==0 else .46)*S(m*PI/5),s*(1 if m%2==0 else .46)*K(m*PI/5)) for m in range(10)];o.append(mk([(0,0,s*.35),(0,0,-s*.35)]+[(u,v,0) for u,v in q],[(0,2+m,2+(m+1)%10) for m in range(10)]+[(1,2+(m+1)%10,2+m) for m in range(10)],'#fff0a8',(x,y,0),em=.95))
    for g in(-1,1):o+=[rock(.85,'#4d529a',400+g,(1.1,.9,1),(g*2.3,.2,0),'#6a78d8',20),rock(.5,'#4d529a',403+g,(1.2,.7,1),(g*2.95,.05,.6),'#6a78d8',14)]
    o+=[lathe([(0,-.1),(1.9,-.1),(1.92,.05),(1.75,.1),(0,.1)],lambda P:mx_(mx('#5a60b0','#8f9be8',np.clip(.5+.7*nz(P,2),0,1)),hx('#a8f4ff'),(np.abs(np.hypot(P[:,0],P[:,2])-1.35)<.06)*.9),seg=34,k=1,sz=.8)]
    fin('foto18',o,ao=.45,dist=.8,ground=0)
# ===== taman jamur =====
def foto19():
    o=[]
    def jm(x,z,h,r,c,k,d=.55):
        o.append(lathe([(0,-.1),(.3*r+.08,-.1),(.2*r+.05,h*.4),(.19*r+.04,h*.85),(.3*r,h)],lambda P:mx('#6a6fb8','#e6e0ff',ss(0,h,P[:,1])),seg=14,k=2,loc=(x,0,z)));o.append(lathe([(0,h-.03),(r*.6,h-.06),(r*.97,h-.1),(r,h+.02),(r*.86,h+r*.32*d*2),(r*.5,h+r*.52*d*2),(0,h+r*.6*d*2)],lambda P:mx_(mx(lt(c,-.25),lt(c,.25),ss(h-.1,h+r*.6,P[:,1])),hx('#c8fff6'),(P[:,1]<h-.02)*.75),seg=26,k=3,loc=(x,0,z),em=lambda P:.2+.6*(P[:,1]<h-.02)))
        for q in range(7):a=q*2.4+k;u=r*(.35+.07*q);y=h+r*.6*d*2*(1-(u/r)**2.2)*.97+.015;o.append(ball((.1*r+.03,.035,.1*r+.03),'#fff6c8',(x+u*K(a),y,z+u*S(a)),seg=8,em=.9))
    jm(0,.1,.62,.72,'#ff7ad9',0,.22);jm(-2.2,-.6,2.3,1.25,'#7a6cff',1);jm(2.3,-.5,1.8,1.05,'#38c8d8',2);jm(.3,-2.2,3.6,1.75,'#c46cff',3);jm(-1.3,-1.9,1.2,.6,'#38c8d8',4);jm(-2.7,.7,.7,.45,'#ff7ad9',5);jm(2.8,.7,.8,.5,'#7a6cff',6);jm(1.5,-1.4,.8,.42,'#ffb84a',7);jm(1.35,.95,.36,.25,'#38c8d8',8);jm(-1.2,.9,.4,.28,'#ffb84a',9)
    for k in range(5):o.append(rock(.35+.12*(k%2),'#4d529a',420+k,(1.2,.7,1),([-1.6,1.9,-3.1,3.2,0][k],.02,[.1,-1.7,-1.0,-.2,-3.6][k]),'#6a78d8',12))
    for j in range(20):a=j*2.4;q=1.0+2.3*((j*7)%10)/10;o.append(ball(.045,['#8ffff0','#ffe98a','#ff9ae6'][j%3],(q*K(a),1.2+1.9*((j*3)%7)/7,q*S(a)-.6),seg=5,em=1,sway=.4))
    fin('foto19',o,ao=.45,dist=.7,ground=0)
if __name__=='__main__':
    reset();k=sys.argv[1]
    for f in k.split(','):globals()[f]()
    done('i_'+k.split(',')[0])
