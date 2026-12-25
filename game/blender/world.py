import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
GR=['#6cc168','#4f8a63','#77503f','#3f4f9a'];SD=['#f3dca6','#a9a894','#5b4b52','#8f94c9'];SEED=[1.2,3.4,5.1,8.3];WD=['#b98a52','#a5885c','#6b4a44','#7a78c4']
def wood(c,f=1.0,ax=0):
    # serat kayu mengikuti panjang papan
    return lambda P:mx(lt(c,-.2),lt(c,.16),np.clip(.5+.28*S_(P[:,(ax+1)%3]*38*f+P[:,(ax+2)%3]*31*f+2*nz(P,1.3*f))+.35*nz(P,4*f),0,1))
def blade(p,h,w,dx,dz,c,sway=1):
    p=np.array(p,float);G=[]
    for t in(0,.4,.75,1):q=p+np.array([dx*t*t,h*t,dz*t*t]);s=np.array([-dz,0,dx]);s=s/(np.linalg.norm(s)+1e-6)*w*(1-t*.94);G.append([q-s,q+s])
    return surf(G,lambda P:mx(lt(c,-.25),lt(c,.28),np.clip((P[:,1]-p[1])/h,0,1)),closed=False,sway=lambda P:np.clip((P[:,1]-p[1])/h,0,1)**1.5*sway)
def leafy(c,p,r,seed,n=60,sz=.2,em=0,sway=.35,seg=14):
    # gumpalan daun: inti bulat + daun-daun kecil mengikuti arah normal
    rg=random.Random(seed);o=[];core=ball((r,r*.85,r),lt(c,-.3),p,seg=seg,sway=sway*.7);o.append(core);V=[];F=[];C=[]
    for i in range(n):
        y=1-1.75*(i+.5)/n;q=i*2.39996+rg.random();k=math.sqrt(max(0,1-y*y));d=np.array([k*K(q),y*.85,k*S(q)]);b=np.array(p)+d*r*.93;u=np.cross(d,[0,1,.2]);u/=np.linalg.norm(u);v=np.cross(u,d);dr=v*(.7+.3*rg.random())+d*.55+u*(rg.random()-.5);dr/=np.linalg.norm(dr);sd=np.cross(dr,d);sd/=np.linalg.norm(sd)+1e-6;L=sz*(.8+.5*rg.random());m=len(V);V+=[b,b+dr*L*.5+sd*L*.34+d*.02,b+dr*L+d*L*.05,b+dr*L*.5-sd*L*.34+d*.02,b+dr*L*.5+d*L*.13];kk=lt(c,.22*y+.16*rg.random()-.08);C+=[lt(kk,-.18),kk,lt(kk,.12),kk,lt(kk,.06)];F+=[(m,m+1,m+4),(m+1,m+2,m+4),(m+2,m+3,m+4),(m+3,m,m+4)]
    o.append(mk(V,F,lambda P:np.array(C),closed=False,sway=sway));return o
def flower(p,c,s=1,ce='#ffd34a',sway=.4):
    o=[];p=np.array(p,float)
    for i in range(5):a=i*1.257;d=np.array([K(a),.25,S(a)]);sd=np.array([-S(a),0,K(a)]);o.append(mk([p,p+d*.07*s+sd*.045*s,p+d*.13*s+[0,.01*s,0],p+d*.07*s-sd*.045*s],[(0,1,2,3)],lambda P:mx(lt(c,-.1),lt(c,.25),ss(0,.13*s,np.linalg.norm(P-p,axis=1))),closed=False,sway=sway))
    o.append(ball(.035*s,ce,p+[0,.02*s,0],seg=7,sway=sway));return o
def nature():
    for i,(h,b,s) in enumerate([(4.7,1.0,1),(4.0,1.7,2),(5.3,.5,3)]):
        o=palm(h,b,s)
        for j in range(7):a=j*.9;o.append(blade((.3*K(a),0,.3*S(a)),.45,.05,.25*K(a),.25*S(a),'#5fb457',.4))
        fin(f'palm{i}',o,ao=.55,dist=1.2,ground=0)
    for i in range(4):
        c=[GR[0],'#4b8f5e','#7a5a3c','#4a5cc0'][i];o=[]
        for p,r in(((0,.42,0),.55),((.55,.3,.15),.4),((-.5,.28,.2),.38),((.05,.28,-.45),.38)):o+=leafy(c,p,r,i*9+int(r*100),105,.25)
        fc=['#ff6f9a','#ffffff','#ff8a3a','#8ffff0'][i];rg=random.Random(i)
        for j in range(8):a=j*.8;o+=flower((K(a)*.5+.05,.72+.16*rg.random(),S(a)*.42+.1),fc,1.15)
        fin(f'bush{i}',o,ao=.65,dist=.6,ground=0)
        c=['#8a8478','#727b76','#453b45','#6a6fae'][i];m=['#5a853f','#4d784a',None,'#5a6fd0'][i]
        fin(f'rock{i}',[rock(.95,c,i*3+1,(1.1,.8,1),(0,.3,0),m,30),rock(.55,c,i*3+2,(1,.8,1),(.95,.17,.25),m,22),rock(.36,c,i*3+3,(1.1,.7,1),(-.75,.1,.6),m,18)],ao=.7,dist=.8,ground=0)
        o=[];g=['#66bd5a','#4f9468','#8a6a48','#5468cc'][i];rg=random.Random(i+5)
        for j in range(11):a=j*2.4;r=.16*math.sqrt(j/11);k=.3+.28*rg.random();o.append(blade((r*K(a),0,r*S(a)),k,.032,.2*K(a)*(.4+rg.random()),.2*S(a)*(.4+rg.random()),lt(g,.12*rg.random())))
        fin(f'tuft{i}',o,ao=0);o=[];fc=[['#ff7fa6','#ffe06a','#ffffff'],['#ffffff','#d9c9ff','#ffd9e6'],['#ff8a3a','#ffb04a','#ff5a3a'],['#8ffff0','#ff9ae6','#fff3a8']][i]
        for j in range(3):a=j*2.1;p=(.17*K(a),.3+.09*j,.17*S(a));o.append(tube([(.08*K(a),0,.08*S(a)),(.11*K(a),p[1]*.6,.11*S(a)),p],[.014,.012,.01],g,seg=5,k=2,sway=lambda P:np.clip(P[:,1],0,.4)));o+=flower(p,fc[j],1.0,sway=.3);o.append(blade((.08*K(a),0,.08*S(a)),.2,.03,.13*S(a),.1*K(a),g,.3))
        fin(f'flow{i}',o,ao=0,)
    # bambu
    rg=random.Random(4);o=[]
    for i in range(8):
        x,z=(rg.random()-.5)*1.4,(rg.random()-.5)*1.3;h=4.2+rg.random()*2.2;tx,tz=(rg.random()-.5)*1.3,(rg.random()-.5)*1.3;n=int(h/.55);c=['#6fa04a','#86b356','#9dbb5e'][i%3];pt=lambda t:np.array([x+tx*t*t,h*t,z+tz*t*t]);P=[];Rr=[]
        for j in range(n):
            for u,r in((0,1.16),(.07,.98),(.5,.94),(.93,.98)):P.append(pt((j+u)/n));Rr.append((.095-.03*j/n)*r)
        o.append(tube(P,Rr,lambda Q,c=c,n=n,h=h:mx(lt(c,.1),lt(c,-.38),np.exp(-(((Q[:,1]*n/h+.5)%1-.5)/.1)**2)),seg=9,k=1,sway=lambda Q,h=h:.45*np.clip(Q[:,1]/h,0,1)**2));V=[];F=[];C=[]
        for j in range(26):
            t=.42+.58*rg.random();b=pt(t);a=rg.random()*7;L=.55+.3*rg.random();d=np.array([K(a),-.25-.4*rg.random(),S(a)]);s=np.array([-S(a),0,K(a)])*.055;m=len(V);k=lt('#5f9e4a',.35*rg.random()-.15);V+=[b,b+d*L*.4+s+[0,.05,0],b+d*L,b+d*L*.4-s+[0,.05,0]];C+=[lt(k,-.2),k,lt(k,.15),k];F.append((m,m+1,m+2,m+3))
        o.append(mk(V,F,lambda P:np.array(C),closed=False,sway=.55))
    for j in range(10):a=j*.7;o.append(blade((.75*K(a),0,.75*S(a)),.5,.05,.2*K(a),.2*S(a),'#5b9158',.4))
    fin('bamboo',o,ao=.55,dist=.8,ground=0)
    st=lambda c:(lambda P:mx_(mx(lt(c,-.22),lt(c,.2),np.clip(.5+.8*nz(P,3.2)+.4*nz(P,9),0,1)),hx('#6f9a62'),ss(.25,.55,nz(P,1.7,3))*ss(.0,.4,P[:,1])*.7))
    fin('lamp',[lathe([(.0,0),(.42,.02),(.44,.12),(.3,.2),(.22,.3),(.17,.7),(.2,1.1),(.32,1.22),(.46,1.3),(.46,1.4),(.0,1.41)],st('#8f949c'),seg=18,k=2),box(.5,.5,.5,'#ffd98a',(0,1.66,0),b=.06,n=2,em=.9)]+[box(.1,.56,.1,st('#7d828c'),(x*.25,1.67,z*.25),b=.025) for x in(-1,1) for z in(-1,1)]+[lathe([(.0,1.9),(.74,1.93),(.78,2.0),(.5,2.14),(.26,2.36),(.12,2.44),(.0,2.45)],st('#6a7079'),seg=6,k=2),ball((.12,.15,.12),st('#7d828c'),(0,2.52,0),seg=12)],ao=.6,dist=.6,ground=0)
    c=lambda P:mx('#1f171c','#4b3a40',np.clip(.4+.9*nz(P,5)+.3*S_(P[:,1]*30),0,1));o=[tube([(0,-.1,0),(.05,.7,.03),(.0,1.5,.1),(.16,2.3,.05),(.1,3.1,.2)],[.34,.2,.16,.11,.03],c,seg=11,k=4)]
    for p in([(.03,1.4,.08),(.45,2.0,.15),(.6,2.6,.05),(.95,3.0,.1)],[(.1,1.9,.08),(-.4,2.3,.25),(-.6,2.9,.2),(-1.0,3.15,.35)],[(.15,2.3,.05),(.1,2.7,-.35),(.35,3.2,-.6)],[(.02,.9,.05),(-.35,1.3,-.25),(-.5,1.8,-.3)]):o.append(tube(p,np.linspace(.1,.015,len(p)),c,seg=8,k=4))
    for i in range(6):a=i*1.05;o.append(tube([(.12*K(a),.3,.12*S(a)),(.4*K(a),.07,.4*S(a)),(.7*K(a),-.06,.7*S(a))],[.13,.08,.02],c,seg=7))
    for p,r in(((.95,3.02,.1),.1),((-1.0,3.18,.35),.09),((.35,3.22,-.6),.08),((-.5,1.83,-.3),.07)):o.append(ball(r,'#ff8a3a',p,seg=8,em=1))
    fin('dead',o,ao=.55,dist=.7,ground=0)
    for i,c in enumerate(['#5dffe1','#a77bff','#ff7ad9']):
        o=[rock(.6,'#4d529a',i+20,(1.2,.45,1.1),(0,.05,0),'#6a78d8',20)];rg=random.Random(i)
        for j,(x,z,h,r,tx,tz) in enumerate([(0,0,2.5,.34,.1,.05),(.42,.1,1.6,.24,.55,.1),(-.38,.18,1.35,.22,-.5,.2),(.05,-.36,1.15,.19,.05,-.45),(.2,.42,.8,.15,.25,.4)]):
            G=[]
            for y,k in((0,.8),(.12,1),(.72,.92),(1,.02)):G.append([(x+tx*y+r*k*K(q)*(1+.12*(m%2)),h*y,z+tz*y+r*k*S(q)*(1+.12*(m%2))) for m,q in enumerate(np.linspace(0,2*PI,6,endpoint=False)+j)])
            o.append(surf(G,lambda P,h=h:mx(lt(c,-.42),lt(c,.5),ss(0,h,P[:,1])),cv=True,cap=True,em=.33,mods=[('BEVEL',dict(width=.02,segments=2,limit_method='ANGLE'))]))
        fin(f'crystal{i}',o,ao=.4,dist=.6,ground=0,sharp=25)
    def capc(P):
        k=mx('#4a3fd0','#9a7dff',ss(1.2,2.2,P[:,1]))
        for j in range(16):a=j*2.4;r=.9*math.sqrt((j+.5)/16);d=np.hypot(P[:,0]-r*K(a),P[:,2]-r*S(a));k=mx_(k,hx('#a8fff2'),ss(.13,.08,d*(1.3 if j%3 else .9))*(P[:,1]>1.4))
        return k
    o=[lathe([(.0,0),(.3,.02),(.24,.2),(.17,.7),(.18,1.2),(.24,1.5),(.0,1.5)],lambda P:mx('#a9a4e0','#f0ecff',ss(0,1.3,P[:,1])),seg=14),lathe([(.2,1.42),(.6,1.36),(.92,1.3),(.99,1.38),(.9,1.62),(.66,1.9),(.32,2.07),(.0,2.12)],capc,seg=40,k=3),lathe([(.18,1.12),(.36,1.04),(.38,1.08),(.2,1.18)],'#d9d2ff',seg=16,k=2,close=False)]
    for a in range(20):q=a*PI/10;o.append(mk([(.2*K(q),1.43,.2*S(q)),(.9*K(q),1.33,.9*S(q)),(.85*K(q),1.42,.85*S(q))],[(0,1,2)],'#c8f8ff',closed=False,em=.4))
    for x,z,s in((.5,.3,.45),(-.42,.42,.33)):o.append(tf(join([lathe([(.0,0),(.16,.02),(.13,.7),(.0,1.0)],'#d9d4ff',seg=10,k=2),lathe([(.1,.92),(.6,.8),(.62,.95),(.36,1.3),(.0,1.42)],lambda P:mx('#5b4ee0','#b49cff',ss(.8,1.4,P[:,1])),seg=18,k=2,em=.25)]),(x,0,z),sc=s))
    fin('mush',o,ao=.5,dist=.7,ground=0)
def thatch(r0,y0,r1,y1,n,rows=4,c='#dcb665',seg=1):
    # atap ijuk bertumpuk
    o=[]
    for j in range(rows):
        t0=j/rows;ra=r0+(r1-r0)*t0+.12;ya=y0+(y1-y0)*t0-.06;t1=min(1,(j+1.7)/rows);rb=r0+(r1-r0)*t1;yb=y0+(y1-y0)*t1;m=n*4;G=[]
        for u in(0,.12,.5,1):G.append([((ra+(rb-ra)*u)*K(q)*(1+.012*((i*7)%5-2)*(1-u)),ya+(yb-ya)*u+.10*S(u*PI)*.6+(-.05*((i*5)%4)/4 if u==0 else 0),(ra+(rb-ra)*u)*S(q)*(1+.012*((i*7)%5-2)*(1-u))) for i,q in enumerate(np.linspace(0,2*PI,m,endpoint=False))])
        G.insert(0,[((ra-.12)*K(q),ya+.03,(ra-.12)*S(q)) for q in np.linspace(0,2*PI,m,endpoint=False)]);o.append(surf(G,lambda P,ya=ya,yb=yb:mx(lt(c,-.34),lt(c,.2),np.clip(ss(ya-.1,yb,P[:,1])*.55+.25+.3*S_(np.arctan2(P[:,2],P[:,0])*m*.5)+.25*nz(P,3),0,1)),cv=True,closed=False))
    return o
def centers():
    w=wood('#8f643a',1,1);o=[lathe([(.0,0),(2.55,0),(2.6,.1),(2.55,.42),(2.4,.48),(.0,.48)],lambda P:mx('#a5764a','#d3a468',np.clip(.5+.5*np.sign(S_(P[:,0]*9))*.35+.4*nz(P*np.array([1,1,6]),1.2),0,1)),seg=40,k=1)]
    for i in range(4):
        a=i*PI/2+.78;x,z=K(a)*2,S(a)*2;o+=[tube([(x,.3,z),(x*1.01,1.7,z*1.01),(x*.98,3.3,z*.98)],[.15,.125,.13],w,seg=12),tube([(x*.98,2.6,z*.98),(x*.55,3.35,z*.55)],[.07,.07],w,seg=8)]
        for y in(.62,2.75):o.append(tube([(x*1.0+.15*K(q),y+.03*S(q*2),z+.15*S(q)) for q in np.linspace(0,2*PI,13)],.035,'#e0c58c',seg=6,k=1,round_=False))
    for i in range(24):a=i*2*PI/24;b=(i+1)*2*PI/24;p,q=np.array([K(a)*1.95,3.0,S(a)*1.95]),np.array([K(b)*1.95,3.0,S(b)*1.95]);m=(p+q)/2;o.append(mk([p,q,m*np.array([1,1,1])-[0,.3,0]],[(0,1,2)],['#ff6a5a','#ffd257','#4ac8c0','#ffffff'][i%4],closed=False,sway=.12))
    o+=thatch(3.35,3.0,.25,5.0,18,5)+[lathe([(.3,4.85),(.34,5.0),(.16,5.2),(.1,5.5),(.0,5.52)],'#a5763c',seg=12)]+[lathe([(.0,.46),(.5,.47),(.3,.6),(.24,.95),(.0,.96)],w,seg=16,k=2),lathe([(.0,.96),(1.12,.97),(1.15,1.03),(1.1,1.09),(.0,1.09)],wood('#c9935a'),seg=28,k=1)]
    for a in(0,2.1,4.2):o.append(lathe([(.0,.48),(.3,.49),(.33,.62),(.29,.82),(.0,.83)],wood('#a5764a',1,1),seg=14,k=2,loc=(1.55*K(a+.5),0,1.55*S(a+.5))))
    o+=[ball((.17,.19,.17),'#6b4627',(.3,1.24,.2),seg=12),ball((.17,.19,.17),'#6fae4a',(.0,1.24,.35),seg=12),ball(.11,'#ff8a3a',(-.35,1.19,.1),seg=10),ball(.1,'#ffb84a',(-.2,1.18,-.12),seg=10),ball((.12,.16,.12),'#fff0b0',(0,2.55,0),seg=12,em=.9),tube([(0,3.4,0),(0,2.7,0)],[.015,.015],'#5b3f22',seg=5)]
    fin('center0',o,ao=.65,dist=1.4,ground=0)
    st=lambda c:(lambda P:mx_(mx(lt(c,-.24),lt(c,.18),np.clip(.5+.8*nz(P,2.4)+.4*nz(P,8),0,1)),hx('#5f9160'),ss(.2,.5,nz(P,1.1,2)+.25*ss(1.5,0,P[:,1]))*.8));rd=lambda P:mx('#8f2a24','#d8523c',np.clip(.5+.5*nz(P,2)+.12*(P[:,1]-3),0,1));o=[lathe([(.0,0),(3.2,0),(3.3,.12),(3.2,.32),(3.0,.36),(.0,.36)],st('#8a8d92'),seg=36,k=1)]
    for g in(-1,1):o+=[tube([(g*2.35,.3,0),(g*2.25,3,0),(g*2.15,5.75,0)],[.34,.3,.27],rd,seg=18),lathe([(.0,.3),(.52,.32),(.55,.5),(.44,.82),(.36,.86)],'#2f2a30',seg=18,k=2,loc=(g*2.34,0,0)),rock(.75,'#8b938e',int(5+g),(1.1,.8,1),(g*2.9,.5,.75),'#5f9a5c',22)]
    def beam(y,L,h,d,up,c):
        G=[]
        for x in np.linspace(-L,L,25):e=up*(abs(x)/L)**2.4;G.append([(x,y+e-h/2,-d/2),(x,y+e+h/2,-d/2*1.15),(x,y+e+h/2,d/2*1.15),(x,y+e-h/2,d/2)])
        return surf(G,c,cv=True,cap=True,mods=[('BEVEL',dict(width=.05,segments=2,limit_method='ANGLE'))])
    o+=[beam(5.95,3.5,.4,.78,.42,rd),beam(6.24,3.75,.22,1.05,.5,'#2f2a30'),beam(4.95,2.85,.32,.42,0,rd),box(.42,.62,.3,'#2f2a30',(0,5.42,0),b=.04),box(.3,.46,.34,'#ffcf5a',(0,5.42,0),b=.03)]
    R=[(x,4.72-.42*(1-(x/2.1)**2),.02) for x in np.linspace(-2.1,2.1,15)];o.append(tube(R,.085,lambda P:mx('#c9b27a','#f0e2b4',(S_(P[:,0]*30+P[:,1]*20)>0)*1.),seg=9,k=2))
    for i in(3,7,11):x,y,z=R[i];o.append(mk([(x-.1,y-.05,z+.06),(x+.12,y-.08,z+.06),(x-.04,y-.3,z+.1),(x+.18,y-.33,z+.1),(x+.0,y-.58,z+.06),(x+.2,y-.6,z+.06)],[(0,1,3,2),(2,3,5,4)],'#fffaf0',closed=False,sway=.2))
    for g in(-1,1):o+=[tube([(g*3.1,6.45,0),(g*3.1,5.95,0)],.018,'#2f2a30',seg=5),lathe([(.12,5.35),(.3,5.42),(.36,5.65),(.3,5.88),(.12,5.95)],lambda P:mx('#ff8a2a','#ffe08a',ss(.4,.0,np.abs(P[:,1]-5.65))),seg=18,k=3,loc=(g*3.1,0,0),em=.7),lathe([(.14,5.93),(.15,6.0)],'#2f2a30',seg=12,k=1,loc=(g*3.1,0,0)),lathe([(.13,5.3),(.14,5.37)],'#2f2a30',seg=12,k=1,loc=(g*3.1,0,0))]
    o.append(lathe([(.0,.34),(.75,.36),(.8,.62),(.95,.8),(.92,.95),(.7,.96),(.6,.82),(.0,.8)],st('#8f949c'),seg=24,k=2,loc=(0,0,1.3)));o.append(lathe([(.0,.86),(.68,.87)],'#7fd0d8',seg=20,k=1,loc=(0,0,1.3),close=False,em=.15))
    fin('center1',o,ao=.65,dist=1.4,ground=0)
    # gunung api
    A=88;G=[]
    for r,y in cat([(6.7,-.3),(6.2,.05),(5.2,1.0),(4.2,2.2),(3.2,3.7),(2.4,5.2),(1.95,6.2),(1.75,6.65),(1.5,6.5),(1.35,6.05),(.1,5.95)],4):
        R=[]
        for i in range(A):
            a=i/A*2*PI;m=float(ss(7,5.5,y)) if r>1.6 else 0;k=1+m*(.07*S(a*5+1)+.06*S(a*9+y*.6)+.035*S(a*17+2+y));k+=.1*noise.noise(Vector((K(a)*2,y*.8,S(a)*2)))*m;R.append((r*k*K(a),y+(.16*S(a*3)+.1*S(a*7)) *(1 if 5.9<y and r>1.4 else 0),r*k*S(a)))
        G.append(R)
    def vc(P):
        a=np.arctan2(P[:,2],P[:,0]);r=np.hypot(P[:,0],P[:,2]);k=mx('#2e2229','#6d5159',np.clip(.35+.7*nz(P,1.1)+.4*nz(P,4)+.05*P[:,1],0,1));k=mx_(k,hx('#8a4a3a'),ss(4.6,6.4,P[:,1])*.6);l=lav(P);k=mx_(k,hx('#ff5a1a'),ss(.25,.6,l));return mx_(k,hx('#ffd25a'),ss(.65,1,l))
    def lav(P):
        a=np.arctan2(P[:,2],P[:,0]);r=np.hypot(P[:,0],P[:,2]);l=np.zeros(len(P))
        for j,(a0,w,end) in enumerate([(.4,.17,.4),(1.75,.12,2.2),(2.9,.16,.9),(4.1,.1,3.0),(5.2,.15,.3)]):d=(a-a0-.13*S_(P[:,1]*1.5+j)+PI)%(2*PI)-PI;l=np.maximum(l,np.exp(-(d*r/(w*3.2))**2)*ss(end,end+.8,P[:,1]))
        return np.maximum(l,(r<1.45)*(P[:,1]>5.6)*1.)
    o=[outward(surf(G,vc,cv=True,closed=False,em=lambda P:ss(.3,.8,lav(P))*.9))]
    for i in range(9):a=i*.7+.2;o.append(rock(.5+.25*(i%3),'#40323a',i+40,(1,.75,1),(5.9*K(a),.15,5.9*S(a)),None,16))
    fin('center2',o,ao=.55,dist=1.2,ground=-.1)
    o=[lathe([(.0,0),(3.0,0),(3.15,.12),(3.0,.45),(2.7,.62),(.0,.66)],lambda P:mx_(mx('#454a92','#7c86d8',np.clip(.5+.8*nz(P,1.8),0,1)),hx('#a8f4ff'),(np.abs(np.hypot(P[:,0],P[:,2])-2.35)<.07)*.9),seg=44,k=2)]
    for j,(x,z,h,r,tx,tz,c) in enumerate([(0,0,6.6,.95,.15,.1,'#5dffe1'),(1.25,.3,4.2,.6,1.0,.2,'#a77bff'),(-1.2,.4,3.7,.56,-1.1,.3,'#ff7ad9'),(.1,-1.2,3.2,.5,.1,-1.0,'#8fe8ff'),(.7,1.15,2.1,.36,.5,.8,'#ffe98a'),(-.75,1.1,1.6,.3,-.4,.7,'#5dffe1')]):
        G=[[(x+tx*y+r*k*K(q)*(1+.1*(m%2)),.4+h*y,z+tz*y+r*k*S(q)*(1+.1*(m%2))) for m,q in enumerate(np.linspace(0,2*PI,7,endpoint=False)+j)] for y,k in((0,.85),(.15,1),(.4,.98),(.76,.8),(1,.02))];o.append(surf(G,lambda P,h=h,c=c:mx(lt(c,-.45),lt(c,.55),ss(.3,h,P[:,1])),cv=True,cap=True,em=.33,mods=[('BEVEL',dict(width=.03,segments=2,limit_method='ANGLE'))]))
    for r,y,t in((2.5,4.3,.3),(1.95,5.3,-.35)):o.append(tf(tube([(r*K(q),0,r*S(q)) for q in np.linspace(0,2*PI,65)],.07,'#ffe9a0',seg=8,k=1,round_=False,em=.45),(0,y,0),(t,0,.2)))
    for i in range(12):a=i*PI/6;o.append(ball((.13,.13,.13),'#fff6c8',(2.6*K(a),.72,2.6*S(a)),seg=8,em=.8))
    fin('center3',o,ao=.45,dist=1,ground=0,sharp=25)
def terrain():
    # dermaga (tanah pulau sekarang di isle3d.py)
    for i in range(4):
        w=WD[i];rg=random.Random(i);o=[]
        for k in range(17):o.append(box(.545,.12,2.7+.1*(rg.random()-.5),wood(lt(w,.12*rg.random()-.06),1,2),(k*.57-.1,rg.random()*.02,0),(0,(rg.random()-.5)*.035,(rg.random()-.5)*.02),b=.03))
        for g in(-1,1):
            o.append(box(9.6,.16,.14,wood(lt(w,-.2)),(4.5,-.13,g*.95),b=.03))
            for k in range(4):
                x=.6+k*2.75;t=.52 if k in(3,) else .34;o.append(tube([(x,-3,g*1.36),(x,-.5,g*1.36),(x,t,g*1.36)],[.17,.15,.14],wood(lt(w,-.16),1,1),seg=11));o.append(ball((.15,.05,.15),lt(w,.15),(x,t+.05,g*1.36),seg=11))
                for y in(.12,.19):o.append(tube([(x+.155*K(q),y,g*1.36+.155*S(q)) for q in np.linspace(0,2*PI,13)],.03,'#e3cf9a',seg=6,k=1,round_=False))
            o.append(tube([(x,.27-.13*S(((x-.6)/2.75)%1*PI),g*1.36) for x in np.linspace(.6,8.85,31)],.035,'#e3cf9a',seg=6,k=1))
            o+=[ball((.17,.2,.17),'#ffe39a',(8.85,.78,g*1.36),seg=12,em=.9),lathe([(.12,.55),(.2,.58),(.19,.62)],'#4a3a34',seg=10,k=1,loc=(8.85,0,g*1.36)),lathe([(.22,.92),(.1,1.04),(.0,1.08)],'#4a3a34',seg=10,k=1,loc=(8.85,0,g*1.36))]
        o+=[box(.55,.42,.5,wood('#a5764a'),(3.6,.27,-.95),(0,.3,0),b=.04),lathe([(.0,0),(.24,0),(.3,.3),(.24,.62),(.0,.62)],wood('#8f5f38',1,1),seg=14,k=2,loc=(1.4,.06,.98))]+[tube([(1.4+r*K(q),y,.98+r*S(q)) for q in np.linspace(0,2*PI,17)],.022,'#4a4a52',seg=5,k=1,round_=False) for r,y in((.295,.22),(.295,.5))]
        o.append(tube([(6.4+.2*K(q)*(1-.0*q),.1+.028*q/2,-.95+.2*S(q)) for q in np.linspace(0,6*PI,49)],.035,'#e3cf9a',seg=6,k=1))
        fin(f'pier{i}',o,ao=.65,dist=.7)
BO=[dict(cap=1,col=['#8a5a30','#c9935a','#5b9ad0']),dict(cap=2,col=['#2f7fa8','#fff3dc','#e8623c']),dict(cap=4,col=['#a81f33','#ffd257','#c9364a']),dict(cap=6,col=['#b87a12','#ffd98a','#ff8a6a']),dict(cap=8,col=['#8f2f52','#ffc4d2','#ff6480']),dict(cap=12,col=['#0b2f38','#2be0c0','#0f8a80'])]
def boats():
    for i,b in enumerate(BO):
        L=1.7+b['cap']*.24;W=.78+b['cap']*.055;c1,c2,c3=b['col'];o=[];N=30
        def sec(t):hw=W*max(.035,1-abs(t)**(2.4 if t>0 else 5)*(.97 if t>0 else .4));y=.56+.6*max(0,t)**2.6+.2*max(0,-t)**3;return hw,y
        G=[]
        for t in np.linspace(-1,1,N):
            hw,y=sec(t);kb=-.3+.32*max(0,t)**3;R=[]
            for u in np.linspace(-1,1,19):a=abs(u);R.append((hw*np.sign(u)*(1-(1-a)**2.3),kb+(y-kb)*a**2.1,t*L+.12*L*a**2*max(0,t)**2))
            G.append(R)
        def hc(P):
            y0=np.interp(P[:,2]/L,np.linspace(-1,1,N),[sec(t)[1] for t in np.linspace(-1,1,N)]);v=(y0-P[:,1]);k=mx(lt(c1,-.2),lt(c1,.14),np.clip(.55+.3*nz(P*np.array([1,3,.5]),2.5),0,1));k*=(1-.33*(np.abs((v*7)%1-.5)>.42))[:,None];k=mx_(k,hx(c2),(v<.13)*1.);return mx_(k,lt(c1,-.5),ss(.05,-.1,P[:,1])*.8)
        o.append(surf(G,hc,closed=True,mods=[('SOLIDIFY',dict(thickness=.06,offset=1))]));o.append(mk([G[0][j] for j in range(19)],[tuple(range(19))],lt(c1,-.05),closed=False,mods=[('SOLIDIFY',dict(thickness=.07,offset=0))]));rim=lambda g:[(g*(sec(t)[0]+.0),sec(t)[1]+.02,t*L+.12*L*max(0,t)**2) for t in np.linspace(-1,1,17)]
        for g in(-1,1):o.append(tube(rim(g),.06,lt(c2,.05),seg=8,k=2))
        o.append(tube([(x*sec(-1)[0],sec(-1)[1]+.02,-L) for x in(-1,0,1)],.06,lt(c2,.05),seg=8,k=1));F=[]
        for t in np.linspace(-.97,.93,24):hw,y=sec(t);hw*=.93;F.append([(x*hw,.21,t*L) for x in np.linspace(-1,1,9)])
        q=surf(F,lambda P:mx('#9a6d3e','#d3a66a',np.clip(.55+.3*nz(P*np.array([5,1,.7]),2)-.7*(np.abs((P[:,0]*4.3)%1-.5)>.43),0,1)),closed=False);
        if sum(p.normal.y for p in q.data.polygons)<0:q.data.flip_normals()
        o.append(q)
        for t in np.linspace(-.7,.62,3+i):
            hw,y=sec(t);o.append(tube([(-hw*.96,y-.06,t*L),(-hw*.88,.3,t*L),(0,.2,t*L),(hw*.88,.3,t*L),(hw*.96,y-.06,t*L)],.035,lt(c1,.12),seg=6,k=3))
        for k in range(b['cap']-1):
            two=b['cap']>2;x=(1 if k%2 else -1)*W*.42 if two else 0;z=L*.5-(k//2 if two else k)*.72;o+=[box(.5,.2,.4,wood('#a5764a'),(x,.31,z),b=.04),box(.5,.12,.42,lambda P:mx(lt(c3,-.12),lt(c3,.2),ss(.36,.52,P[:,1])),(x,.45,z),b=.055,n=3),box(.5,.3,.09,c3,(x,.6,z-.2),(-.15,0,0),b=.04,n=3)]
        def sail(z,h,w,ca,cb,em=0):
            o.append(tube([(0,.1,z),(0,h*.5,z),(0,h+.25,z)],[.085,.07,.04],wood('#8a5a30',1,1),seg=10));y0,y1=h*.4,h*.95
            o.append(tube([(-w*.55,y1,z),(w*.55,y1,z)],[.045,.045],'#8a5a30',seg=8));o.append(tube([(-w*.52,y0,z),(w*.52,y0,z)],[.04,.04],'#8a5a30',seg=8));G=[]
            for v in np.linspace(0,1,34):G.append([(w*(u-.5)*(1-.06*S(v*PI)),y0+(y1-y0)*v,z+.08+.42*S(v*PI)**.8*S(u*PI)**.8) for u in np.linspace(0,1,34)])
            def scn(P):
                v=(P[:,1]-y0)/(y1-y0);u=P[:,0]/w;k=mx(lt(ca,-.08),lt(ca,.1),np.clip(.5+.4*S_(u*26),0,1));k=mx_(k,hx(cb),((v>.12)&(v<.24)|(v>.82)&(v<.9))*1.)
                if i in(2,3,4,5):d=np.hypot(u*w,(v-.54)*(y1-y0));r=min(w,y1-y0)*.24;k=mx_(k,hx(cb),((d<r)&(d>r*.78)|(d<r*.45))*1.)
                return k
            o.append(surf(G,scn,closed=False,sway=lambda P:.10*S_(np.clip((P[:,1]-y0)/(y1-y0),0,1)*PI),em=em));fl=[(0,h+.22,z),(0,h+.08,z)];o.append(mk([(0,h+.24,z),(0,h+.02,z),(.03,h+.1,z-.55)],[(0,1,2)],cb,closed=False,sway=.4))
            for g in(-1,1):o.append(tube([(g*w*.5,y0,z),(g*W*.85,.62,z-.7)],.014,'#e3cf9a',seg=4))
        if i==0:o+=[box(1.3,.07,.3,wood('#b98350'),(0,.5,.55),b=.025),ball((.16,.1,.16),'#e8623c',(.3,.6,.55),seg=10)]
        if i==1:sail(.35,3.3,2.0,'#fff3dc','#e8623c');[o.append(tube([(g*W*.7,.5,-.3),(g*(W+.7),.3,-.2),(g*(W+.85),-.05,-.1)],.04,'#d9b073',seg=7)) for g in(-1,1)];[o.append(tube([(g*(W+.85),-.06,-1.3),(g*(W+.87),-.12,0),(g*(W+.85),.0,1.35)],[.06,.09,.05],'#c9935a',seg=9)) for g in(-1,1)]
        def drag(cc,cm,z0,y0,s):
            q=[tube([(0,0,-.35),(0,.5,-.1),(0,.95,.05),(0,1.3,.2)],[.36,.27,.23,.22],lambda P:mx(cc,cm,ss(.1,.25,P[:,2]-.12*P[:,1])*.8+.0),seg=16),fuse([ball((.25,.24,.3),cc,(0,1.4,.28),seg=16),ball((.17,.13,.28),cc,(0,1.33,.58),seg=14),ball((.07,.06,.07),cc,(.09,1.43,.8),seg=8),ball((.07,.06,.07),cc,(-.09,1.43,.8),seg=8)],.03,3,700)]
            q.append(tube([(-.14,1.27,.5),(-.1,1.24,.8),(0,1.24,.87),(.1,1.24,.8),(.14,1.27,.5)],.02,'#5a1420',seg=5))
            for g in(-1,1):
                q+=[eye(.085,(g*.16,1.48,.45),(g*.7,.15,.7),'#ffcf3a',18),tube([(g*.12,1.58,.2),(g*.2,1.85,.02),(g*.24,2.0,-.25)],[.065,.045,.008],'#fff0cf',seg=8),tube([(g*.1,1.4,.82),(g*.35,1.35,1.0),(g*.45,1.1,.95)],[.03,.022,.005],cm,seg=6)]
                for k in range(3):q.append(tube([(g*.2,1.3-.12*k,.12),(g*.38,1.33-.12*k,-.08),(g*.5,1.3-.1*k,-.3)],[.055,.04,.006],lt(cm,.1*k),seg=6))
            for k in range(6):q.append(tube([(0,1.6-.23*k,.02-.07*k),(0,1.75-.23*k,-.16-.07*k),(0,1.8-.23*k,-.34-.06*k)],[.075,.05,.006],cm,seg=7))
            return tf(join(q),(0,y0,z0),sc=s)
        if i==2:sail(-.1,3.8,2.5,'#e8433c','#ffd257');o.append(drag('#d1263f','#ffcf4a',L*1.02,.75,.95));o.append(fan([(0,.7,-L+.1),(0,.6,-L-.05)],[(0,2.0,-L-.35),(0,1.2,-L-1.1)],'#ffcf4a','#d1263f',n=14,m=5,nrm=(1,0,0)))
        if i==3:
            sail(0,4.2,2.9,'#ffe9bd','#e6a21e')
            for g in(-1,1):
                for k in range(8):z=-L*.8+k*L*.22;hw,y=sec(z/L);q=.45+.22*(k%2);o.append(tube([(g*hw,y,z),(g*(hw+.14),y+q*.5,z),(g*(hw+.1),y+q,z+.05)],[.09,.075,.05],'#ff8a6a' if k%2 else '#ffb23d',seg=9));o.append(tube([(g*(hw+.12),y+q*.45,z),(g*(hw+.3),y+q*.75,z+.08)],[.05,.035],'#ff8a6a' if k%2 else '#ffb23d',seg=8));o.append(ball(.06,'#fff3cf',(g*(hw+.1),y+q+.04,z+.05),seg=8))
            o.append(crown(.5,'#ffcf3a','#ff5a6a',(0,1.75,L*1.02),(.25,0,0)))
        if i==4:
            sail(.2,4.7,3.2,'#ffe6ee','#ff5f80')
            for g in(-1,1):
                for k in range(7):q=k/6;r=np.array([g*(W+.02),.75+.06*k,.3-.28*k]);t=r+np.array([g*(1.9-.95*q),1.0+.55*q,-.75-.55*q]);m=(r+t)/2+[0,.18,0];o.append(fan([r+[0,.0,.16],m+[0,.05,.2]],[r-[0,.02,.12],t],['#ffb3c6','#ff6f90','#fff0f4'][k%3],'#fff6f0',n=10,m=4,wave=.012,nrm=(0,1,0),sway=.06))
            for k in range(5):a=(k-2)*.35;o.append(fan([(0,.75,-L+.15),(S(a)*.7,1.3,-L-.45)],[(S(a)*.2,.75,-L-.05),(S(a)*1.6,1.7+.35*K(a*2),-L-1.35)],['#ff6480','#ffc4d2'][k%2],'#fff0f4',n=9,m=4,nrm=(1,0,0),sway=.06))
            o+=[fuse([ball((.2,.2,.24),'#ffd7e2',(0,1.75,L*1.12),seg=14),tube([(0,.85,L*.9),(0,1.3,L*1.0),(0,1.68,L*1.08)],[.22,.15,.15],'#ff8aa6',seg=12)],.03,3,500),tube([(0,1.74,L*1.12+.2),(0,1.66,L*1.12+.48)],[.09,.01],'#ffb83a',seg=8)]+[eye(.05,(g*.16,1.82,L*1.12+.1),(g,.1,.5),'#5a1430',14) for g in(-1,1)]+[tube([(0,1.93,L*1.12-.02),(g*.12,2.2,L*1.12-.1),(g*.22,2.32,L*1.12-.3)],[.03,.025,.006],'#ff5f80',seg=6) for g in(-1,0,1)]
        if i==5:
            sail(.9,5.3,3.5,'#0f4a50','#5dffe1',.12);sail(-1.5,4.4,2.9,'#123f48','#5dffe1',.12);o.append(drag('#0f6f72','#8dfff0',L*1.0,.85,1.15))
            for g in(-1,1):
                for k in range(8):z=-L*.86+k*L*.23;hw,y=sec(z/L);h=.7+.35*(k%2);o.append(tube([(g*hw,y-.05,z),(g*(hw+.17),y+h*.45,z-.04),(g*(hw+.08),y+h*.8,z-.12),(g*(hw+.22),y+h*1.15,z-.25)],[.13,.11,.06,.005],lambda P,y=y,h=h:mx('#0f9a90','#d6fff6',ss(y,y+h,P[:,1])),seg=9,em=.6))
            for k in range(7):t=-.8+k*.26;hw,y=sec(t);[o.append(ball(.055,'#ffe98a',(g*(hw+.05),y-.13,t*L),seg=8,em=.8)) for g in(-1,1)]
            o.append(fan([(0,.75,-L+.1),(0,.6,-L)],[(0,2.9,-L-.5),(0,1.4,-L-1.6)],'#1fc9b4','#eafffb',n=16,m=6,nrm=(1,0,0),em=.35))
        fin(f'boat{i}',o,ao=.6,dist=.8)
def shop():
    o=[box(3.25,.85,.66,wood('#c08447'),(0,.52,.75),b=.03)]
    for k in range(9):o.append(box(.33,.8,.05,wood(lt('#c9935a',.08*(k%2)),1,1),(-1.46+k*.365,.52,1.09),b=.015))
    o+=[box(3.5,.12,.98,wood('#f0dcb8'),(0,1.0,.77),b=.04),box(3.4,.1,.1,'#7a4c28',(0,.16,1.1),b=.02)]
    for g in(-1,1):o+=[tube([(g*1.62,0,1.12),(g*1.6,1.5,1.12),(g*1.6,2.76,1.12)],[.1,.085,.085],wood('#7a4c28',1,1),seg=11),tube([(g*1.62,0,-.9),(g*1.6,1.7,-.9),(g*1.6,3.18,-.9)],[.1,.085,.085],wood('#7a4c28',1,1),seg=11),tube([(g*1.6,2.4,1.12),(g*1.15,2.86,1.12)],.05,'#7a4c28',seg=7),tube([(g*1.6,2.78,1.12),(g*1.6,3.12,-.9)],.06,'#7a4c28',seg=7)]
    o.append(tube([(-1.72,2.76,1.12),(1.72,2.76,1.12)],.065,'#7a4c28',seg=8));o.append(tube([(-1.72,3.14,-.9),(1.72,3.14,-.9)],.065,'#7a4c28',seg=8))
    # tenda bergaris
    G=[]
    for v in np.linspace(0,1,12):G.append([(x,3.42-.52*v-.1*S(v*PI)+.05*K((x+1.89)/.54*2*PI)*(.3+v),-1.0+2.65*v) for x in np.linspace(-1.89,1.89,57)])
    for v in(.4,.8,1.0):G.append([(x*(1+.0*v),2.9-.36*v*(.62+.38*abs(S((x+1.89)/.54*PI))),1.65+.05*v) for x in np.linspace(-1.89,1.89,57)])
    o.append(surf(G,lambda P:mx_(np.tile(hx('#fff8ec'),(len(P),1)),hx('#e4403a'),(np.floor((P[:,0]+1.89)/.54+1e-4).astype(int)%2==0)*1.),closed=False,sway=lambda P:.06*ss(2.95,2.6,P[:,1]),mods=[('SOLIDIFY',dict(thickness=.03))]))
    o+=[box(2.2,.78,.12,wood('#1f6f9e',.6),(0,3.86,.95),b=.05),box(2.32,.1,.16,'#f0dcb8',(0,4.27,.95),b=.03),box(2.32,.1,.16,'#f0dcb8',(0,3.45,.95),b=.03)]+[tube([(g*.8,3.4,.7),(g*.8,3.5,.95)],.05,'#7a4c28',seg=6) for g in(-1,1)]
    q=ball((.52,.25,.05),'#ffffff',(.08,3.86,1.02),seg=22);o+=[q,fan([(-.4,3.92,1.03),(-.4,3.8,1.03)],[(-.78,4.1,1.03),(-.78,3.62,1.03)],'#ffffff',n=9,m=3,wave=.005),ball(.05,'#0e2a3d',(.38,3.92,1.07),seg=10),tube([(.14,3.98,1.08),(.2,3.86,1.09),(.14,3.74,1.08)],.014,'#1f6f9e',seg=5)]
    # peti es berisi ikan
    o+=[box(1.15,.3,.66,wood('#8a5a34'),(-.95,1.18,.78),b=.03)];rg=random.Random(2)
    for k in range(46):o.append(tf(box(.13,.1,.12,lt('#cfeefc',.3*rg.random()),b=.025,n=1),(-.95+(rg.random()-.5)*1.0,1.34+.05*rg.random(),.78+(rg.random()-.5)*.52),(rg.random()*3,rg.random()*3,0)))
    def mini(p,ry,c,cb):
        q=[lathe([(.01,-.3),(.07,-.24),(.115,-.08),(.105,.08),(.05,.22),(.025,.28)],lambda P:mx(cb,c,ss(-.05,.03,P[:,2])),seg=14,sx=1,sz=.62,rot=(0,0,PI/2)),fan([(.27,.03,0),(.27,-.03,0)],[(.45,.13,0),(.45,-.13,0)],lt(c,-.2),n=8,m=2)]
        for g in(-1,1):q.append(ball(.024,'#10131f',(-.2,.035,g*.05),seg=7))
        return tf(join(q),p,(1.35,ry,0),1.1)
    for k,(x,z,c) in enumerate([(-1.25,.72,'#ff7048'),(-1.0,.86,'#3f8fbf'),(-.75,.7,'#e6ae2e'),(-.95,.6,'#d2425a')]):o.append(mini((x,1.47,z),.4*(-1)**k,c,'#fff3dc'))
    st='#c9d2d8';o+=[lathe([(.0,1.06),(.24,1.07),(.26,1.1),(.22,1.17),(.1,1.2),(.07,1.36),(.0,1.37)],'#4a5a68',seg=18,k=2,loc=(.98,0,.78)),lathe([(.0,1.38),(.2,1.4),(.33,1.46),(.34,1.475),(.2,1.43),(.0,1.41)],st,seg=22,k=2,loc=(.98,0,.78)),lathe([(.0,0),(.15,0),(.15,.03),(.0,.03)],'#fffaf0',seg=18,k=1,loc=(.98,1.17,.98),rot=(1.2,0,0))]
    for k in range(3):o.append(lathe([(.0,0),(.07,0),(.075,.1),(.05,.15),(.05,.17),(.0,.17)],['#ffd257','#7fd0a0','#ff9a8a'][k],seg=10,k=1,loc=(.25+.19*k,1.06,.95)))
    for g in(-1,1):o+=[tube([(g*1.35,2.88,1.3),(g*1.35,2.62,1.3)],.01,'#5b3f22',seg=4),ball((.13,.15,.13),'#ffe39a',(g*1.35,2.48,1.3),seg=12,em=.9)]
    o+=[tf(tube([(.27*K(q),.27*S(q),0) for q in np.linspace(0,2*PI,33)],.075,lambda P:mx_(np.tile(hx('#ffffff'),(len(P),1)),hx('#e4403a'),(S_(np.arctan2(P[:,1],P[:,0])*4)>0)*1.),seg=10,k=1,round_=False),(1.73,1.75,1.2),(0,.5,0)),lathe([(.0,0),(.3,0),(.36,.3),(.32,.62),(.0,.62)],wood('#8f5f38',1,1),seg=16,k=2,loc=(-2.15,.03,.9))]
    fin('stall',o,ao=.65,dist=1,ground=0)
def misc():
    HC=['#b9c6cf','#d9a94a','#a06be0','#ffc93d','#ff5470','#3dffd8']
    for i,c in enumerate(HC):
        m=lambda P,c=c:mx(lt(c,-.25),lt(c,.4),np.clip(.5+.5*S_(P[:,1]*5+P[:,0]*4),0,1));e=.5 if i==5 else .1 if i==4 else 0;o=[tube([(.15*K(q),.98+.15*S(q),0) for q in np.linspace(0,2*PI,25)],.05,m,seg=9,k=1,round_=False,em=e),tube([(0,.84,0),(0,.4,0),(0,.0,0),(.08,-.26,0),(.31,-.39,0),(.54,-.27,0),(.63,-.02,0),(.64,.2,0),(.66,.36,0)],[.058,.062,.066,.074,.078,.07,.056,.034,.004],m,seg=11,k=4,em=e),tube([(.64,.2,0),(.55,.1,0),(.47,.0,0)],[.045,.03,.004],m,seg=8,em=e)]
        if i==0:o.append(tube([(.075*K(q),.55+.008*q,.075*S(q)) for q in np.linspace(0,8*PI,65)],.014,'#e8e2d0',seg=5,k=1))
        if i==1:o+=[lathe([(.07,.56),(.12,.6),(.12,.68),(.07,.72)],'#fff3cf',seg=14,k=2),lathe([(.07,.44),(.1,.47),(.07,.5)],'#fff3cf',seg=14,k=2)]
        if i==2:
            for k in range(6):o.append(tube([(-.03,.7-.17*k,0),(-.14,.75-.17*k,0),(-.23,.84-.17*k,0)],[.045,.03,.003],'#f0dcff',seg=7))
        if i==3:o+=[ball((.12,.14,.09),'#ff4a5a',(0,.62,.02),seg=14,em=.2),tube([(.14*K(q),.62+.16*S(q),.02) for q in np.linspace(0,2*PI,21)],.025,'#fff3cf',seg=6,k=1,round_=False)]
        if i==4:
            for k in range(3):o.append(tube([(-.02,.74-.3*k,0),(-.2,.8-.3*k,0),(-.38,1.0-.32*k,0)],[.1,.065,.004],lambda P:mx('#ff9aa6','#fff6e6',ss(-.05,-.25,P[:,0])),seg=9))
            o+=[ball((.1,.12,.08),'#ffd257',(0,.6,.05),seg=12,em=.5),ball((.02,.09,.03),'#3a0a14',(0,.6,.125),seg=8)]
        if i==5:
            G=[[(.15*k*K(q),.62+y,.15*k*S(q)) for q in np.linspace(0,2*PI,6,endpoint=False)] for y,k in((-.24,.05),(0,1),(.24,.05))];o.append(surf(G,'#ffffff',cv=True,cap=True,em=1))
            for r,t,u in((.32,1.1,.4),(.26,-.7,.5)):o.append(tf(tube([(r*K(q),0,r*S(q)) for q in np.linspace(0,2*PI,33)],.02,'#ffe98a',seg=6,k=1,round_=False,em=.9),(0,.62,0),(t,0,u)))
            for k in range(3):o.append(tube([(-.03,.3-.2*k,0),(-.17,.38-.2*k,0),(-.2,.52-.2*k,0)],[.05,.03,.003],'#d6fff6',seg=7,em=.8))
        fin(f'hook{i}',o,ao=.35,dist=.3)
    c='#ffffff';o=crown(.38,'#ffffff','#ffffff',(0,.02,0));fin('crown',[o],ao=.4,dist=.3,tint='#808080')
    fin('bob',[lathe([(.0,-.2),(.09,-.175),(.17,-.08),(.2,.02),(.175,.12),(.09,.2),(.035,.25),(.0,.26)],lambda P:mx_(mx('#ffffff','#fff6ec',P[:,1]*0),hx('#f23a34'),ss(.0,.02,P[:,1])),seg=22,k=4),tube([(.198*K(q),.012,.198*S(q)) for q in np.linspace(0,2*PI,25)],.012,'#2a2a34',seg=5,k=1,round_=False),tube([(0,.24,0),(0,.42,0)],[.025,.018],'#2a2a34',seg=7),ball(.035,'#ffd257',(0,.44,0),seg=8),tube([(0,-.19,0),(0,-.27,0)],.02,'#8a8f98',seg=6)],ao=.3,dist=.2)
    for i in range(3):
        rg=random.Random(i+3);L=[ball((5,3,3.4),'#ffffff',(0,.3,0),seg=18)]
        for k in range(9):s=(k-4)/4;L.append(ball((2.3+1.5*rg.random())*(1-.35*abs(s)),'#ffffff',(s*7.5,-.2+1.8*(1-s*s)*rg.random()+.4,(rg.random()-.5)*3),seg=14))
        q=fuse(L,.42,5,900);P=co(q);P[:,1]=np.where(P[:,1]<-1.0,-1.0+(P[:,1]+1.0)*.22,P[:,1]);setco(q,P);paint(q,lambda P:mx('#b9cbe0','#ffffff',ss(-1.5,2.4,P[:,1])));fin(f'cloud{i}',[q],ao=.3,dist=2.2,tint='#8fa8c8')
    wh=lambda P:mx('#dfe6ee','#ffffff',ss(-.1,.1,P[:,1]));fin('gull',[tube([(0,-.02,-.62),(0,0,-.4),(0,.02,0),(0,.05,.32),(0,.1,.5),(0,.1,.6)],[.03,.09,.15,.12,.1,.06],wh,seg=12,k=3),tube([(0,.09,.62),(0,.08,.74),(0,.04,.8)],[.035,.025,.006],'#ffa22e',seg=7),fan([(-.05,0,-.52),(.05,0,-.52)],[(-.17,0,-.86),(.17,0,-.86)],'#ffffff','#4a5664',n=8,m=3,nrm=(0,1,0))]+[ball(.018,'#12141f',(g*.075,.14,.54),seg=6) for g in(-1,1)],ao=.3,dist=.3)
    G=[]
    for x in np.linspace(0,1,13):l=.2*(1-x**2.2)+.03;G.append([(x*1.25,.05*S(x*PI)+.05*K(u*PI-PI/2)*(1-x)*.6,.09-.32*x*x*.8-(u-.5)*2*l) for u in np.linspace(0,1,8)])
    q=surf(G,lambda P:mx_(mx('#ffffff','#a9b8c8',ss(-.05,-.3,P[:,2]+.25*P[:,0]**2)*.6),hx('#2f3a46'),ss(.95,1.05,P[:,0])),closed=False);fin('wing',[q],ao=0)
    o=[tube([(0,-.42,0),(0,-.1,0),(0,.12,0)],[.062,.066,.06],lambda P:mx('#c79a62','#e8c794',np.clip(.5+1.1*nz(P,14),0,1)),seg=12,k=2),lathe([(.0,-.5),(.07,-.49),(.075,-.43),(.05,-.4)],'#2b2430',seg=12,k=2),tube([(0,.1,0),(0,.25,0),(0,.42,0)],[.05,.052,.045],'#2b2430',seg=11,k=2),lathe([(.0,-.07),(.155,-.07),(.16,-.045),(.07,-.035),(.07,.035),(.16,.045),(.155,.07),(.0,.07)],'#ffffff',seg=20,k=1,rot=(0,0,PI/2),loc=(0,.26,.17)),lathe([(.0,-.036),(.12,-.036),(.12,.036),(.0,.036)],'#f0f4f8',seg=18,k=1,rot=(0,0,PI/2),loc=(0,.26,.17)),tube([(0,.26,.02),(0,.26,.12)],.035,'#8a939e',seg=7),tube([(.07,.26,.17),(.13,.26,.17),(.14,.17,.13)],.017,'#d9dee4',seg=6),ball((.035,.03,.03),'#2b2430',(.17,.16,.125),seg=8)]
    fin('handle',o,ao=.4,dist=.2)
if __name__=='__main__':
    reset();k=sys.argv[1]
    for f in k.split(','):globals()[f]()
    done('w_'+k.split(',')[0])
