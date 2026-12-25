import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
# tulang: nama, induk, pangkal, ujung
BN=[('hips',-1,(0,.84,0),(0,.98,0)),('spine',0,(0,.98,0),(0,1.24,0)),('chest',1,(0,1.24,0),(0,1.56,0)),('head',2,(0,1.62,0),(0,2.2,0)),
('uaR',2,(.36,1.5,0),(.43,1.14,0)),('faR',4,(.43,1.14,0),(.46,.8,0)),('haR',5,(.46,.8,0),(.47,.62,0)),('uaL',2,(-.36,1.5,0),(-.43,1.14,0)),('faL',7,(-.43,1.14,0),(-.46,.8,0)),('haL',8,(-.46,.8,0),(-.47,.62,0)),
('thR',0,(.18,.8,0),(.19,.46,0)),('shR',10,(.19,.46,0),(.19,.13,0)),('ftR',11,(.19,.13,0),(.19,.06,.2)),('thL',0,(-.18,.8,0),(-.19,.46,0)),('shL',13,(-.19,.46,0),(-.19,.13,0)),('ftL',14,(-.19,.13,0),(-.19,.06,.2)),('pack',2,(0,1.45,-.3),(0,1.0,-.45)),('eyes',3,(0,2.035,.376),(0,2.12,.376)),('lash',3,(0,2.19,.38),(0,2.24,.38)),('brow',3,(0,2.28,.39),(0,2.32,.39)),('mouth',3,(0,1.868,.4),(0,1.9,.4))]
ID={b[0]:i for i,b in enumerate(BN)}
TAG={1:['hips','spine','chest'],2:['head'],3:['chest','uaR','faR'],4:['uaR','faR','haR'],5:['haR'],6:['chest','uaL','faL'],7:['uaL','faL','haL'],8:['haL'],9:['hips','thR','shR'],10:['shR','ftR'],11:['hips','thL','shL'],12:['shL','ftL'],13:['pack'],14:['chest'],15:['hips'],16:['chest','head'],17:['eyes'],18:['lash'],19:['brow'],20:['mouth']}
SOFT={1:.09,3:.05,6:.05,4:.05,7:.05,9:.07,11:.07,10:.03,12:.03,16:.08}
def rig(P,pt):
    n=len(P);J=np.zeros((n,4));W=np.zeros((n,4));pt=np.round(pt).astype(int)
    for t in np.unique(pt):
        ix=np.where(pt==t)[0];bs=TAG[t];Q=P[ix];D=[]
        for b in bs:
            a,c=np.array(BN[ID[b]][2]),np.array(BN[ID[b]][3]);d=c-a;u=np.clip(((Q-a)@d)/(d@d),0,1);D.append(np.linalg.norm(Q-a-u[:,None]*d,axis=1))
        D=np.array(D).T;w=np.exp(-(D-D.min(1,keepdims=True))/SOFT.get(t,.03));w[w<.03]=0;w/=w.sum(1,keepdims=True)
        for k,b in enumerate(bs[:4]):J[ix,k]=ID[b];W[ix,k]=w[:,k]
    return J,W
SK='#a9693f'
def head(sk,o,girl=False,hair='#2a1816'):
    # kepala: tengkorak, pipi, dagu, dan telinga dilebur jadi satu
    h=fuse([ball((.44,.44,.43),sk,(0,2.1,0),seg=24),ball((.36,.25,.33),sk,(0,1.92,.07),seg=20),ball((.15,.13,.13),sk,(.2,1.94,.25),seg=14),ball((.15,.13,.13),sk,(-.2,1.94,.25),seg=14),ball((.055,.05,.06),sk,(0,2.0,.425),seg=12),ball((.06,.1,.07),sk,(.44,2.04,-.01),seg=12),ball((.06,.1,.07),sk,(-.44,2.04,-.01),seg=12)],.03,5,2300,pt=2)
    def c(P):
        k=mx(lt(sk,-.12),lt(sk,.08),ss(1.7,2.3,P[:,1]))
        for g in(-1,1):k=mx_(k,hx('#ff6f5a'),.42*np.exp(-(((P[:,0]-g*.25)/.095)**2+((P[:,1]-1.95)/.065)**2))*(P[:,2]>.1));k=mx_(k,hx('#c8553f'),.35*np.exp(-(((P[:,0]-g*.47)/.04)**2+((P[:,1]-2.04)/.06)**2)))
        return mx_(k,hx('#d8694c'),.22*np.exp(-((P[:,0]/.06)**2+((P[:,1]-2.0)/.05)**2))*(P[:,2]>.35))
    o.append(paint(h,c,pt=2))
    for g in(-1,1):
        def ec(P):
            x,y=P[:,0]/.082,P[:,1]/.118;q=np.hypot(x-(-g*.1),(y+.02)*.92);k=np.tile(hx('#fffdf8'),(len(P),1));k=mx_(k,hx('#3b2113'),ss(.78,.7,q));k=mx_(k,hx('#8a4f24'),ss(.62,.4,np.hypot(x-(-g*.1),y+.38))*.85);k=mx_(k,hx('#0c0810'),ss(.46,.38,q));return k
        E=ball((.082,.118,.05),ec,(g*.165,2.075,.376),(.02,g*.36,0),seg=32,pt=17);o.append(E);o+=[ball((.024,.03,.014),'#ffffff',(g*.165+.03,2.125,.426),seg=8,em=1,pt=17),ball((.012,.014,.01),'#ffffff',(g*.165-.03,2.03,.424),seg=6,em=.9,pt=17)]
        o.append(tube([(g*.165+.1*K(q),2.085+.128*S(q),.4-.03*abs(K(q))*(1 if K(q)*g<0 else 2.4)) for q in np.linspace(.18 if g>0 else .02,PI-(.02 if g>0 else .18),7)],[.007,.013,.016,.017,.016,.013,.007],'#1a0d0f',seg=6,k=2,pt=18))
        if girl:o.append(tube([(g*.262,2.13,.35),(g*.31,2.165,.325)],[.012,.003],'#1a0d0f',seg=5,k=1,pt=18))
        o.append(tube([(g*.075,2.265,.41),(g*.165,2.3,.385),(g*.26,2.262,.335)],[.014,.024,.008],hair,seg=6,pt=19))
    o.append(tube([(-.095,1.888,.392),(-.05,1.862,.41),(0,1.854,.416),(.05,1.862,.41),(.095,1.888,.392)],[.008,.014,.016,.014,.008],'#5a1f1c',seg=7,k=3,pt=20))
    return o
def lock(p,q,r,w,c,b=(0,0,0),pt=2):p,q=np.array(p,float),np.array(q,float);m=(p+q)/2+np.array(b);return tube([p,m,q],[r,r*.85,.006],lambda P:mx(lt(c,-.1),lt(c,.13),ss(-1,1,S_(P[:,0]*50+P[:,1]*20))),seg=7,k=4,flat=w,pt=pt)
def arms(o,sl,sk,cuff):
    for g,a,b,c in((1,3,4,5),(-1,6,7,8)):
        X=lambda P:[(g*x,y,z) for x,y,z in P];o.append(tube(X([(.24,1.5,-.01),(.352,1.47,0),(.41,1.3,0),(.432,1.14,0),(.44,1.06,0)]),[.125,.128,.113,.11,.115],lambda P:mx(lt(sl,-.18),lt(sl,.12),ss(1.0,1.5,P[:,1])+.12*nz(P,9)),seg=14,pt=a))
        o.append(tube([(g*.44+.122*K(q),1.045+.012*S(q*3),.122*S(q)) for q in np.linspace(0,2*PI,19)],.03,cuff,seg=8,k=1,round_=False,pt=b))
        o.append(tube(X([(.434,1.14,0),(.446,1.0,.0),(.458,.88,0),(.464,.78,0)]),[.085,.088,.076,.066],lambda P:mx(sk,lt(sk,.06),ss(.8,1.1,P[:,1])),seg=12,pt=b))
        L=[ball((.062,.085,.082),sk,(g*.468,.7,.01),seg=14)]
        for f in range(3):z=.055-.05*f;L.append(tube(X([(.476,.65,z),(.492,.595,z+.005),(.462,.555,z+.01),(.425,.572,z+.01)]),[.031,.03,.028,.024],sk,seg=9))
        L.append(tube(X([(.44,.73,.07),(.405,.68,.1),(.4,.63,.09)]),[.032,.03,.024],sk,seg=9));h=fuse(L,.016,3,420,.03,pt=c);o.append(h)
def legs(o,tr,boot,sole):
    for g,a,b in((1,9,10),(-1,11,12)):
        X=lambda P:[(g*x,y,z) for x,y,z in P]
        o.append(tube(X([(.13,.92,0),(.168,.8,0),(.185,.62,.005),(.19,.46,.01),(.19,.38,0),(.19,.31,0)]),[.17,.178,.158,.145,.14,.1],lambda P:mx(lt(tr,-.22),lt(tr,.14),ss(.35,.95,P[:,1])+.14*nz(P,8)),seg=16,pt=a))
        L=[tube(X([(.19,.38,0),(.19,.26,0),(.19,.13,.0)]),[.138,.12,.125],boot,seg=14),ball((.125,.105,.21),boot,(g*.195,.115,.09),seg=18),ball((.12,.11,.12),boot,(g*.195,.12,.17),seg=14)];q=fuse(L,.028,4,700,pt=b);P=co(q);P[:,1]=np.maximum(P[:,1],.045);setco(q,P);paint(q,lambda P:mx_(mx(lt(boot,-.2),lt(boot,.2),ss(.0,.4,P[:,1])),lt(boot,-.35),.6*np.exp(-((P[:,1]-.19-.25*P[:,2])/.012)**2)),pt=b);o.append(q)
        o.append(tube([(g*.19+.142*K(q),.385,.142*S(q)) for q in np.linspace(0,2*PI,19)],.027,lt(boot,.3),seg=8,k=1,round_=False,pt=b))
        A=[(g*.195+x*1.06,y,z) for x,y,z in[]];so=[]
        for y in(.0,.052):so.append([(g*.195+(.133-.012*S(q)*0)*K(q)*(1+.08*S(q)),y,.095+(.222)*S(q)) for q in np.linspace(0,2*PI,24,endpoint=False)])
        o.append(surf(so,sole,cv=True,cap=True,pt=b,mods=[('BEVEL',dict(width=.014,segments=2,limit_method='ANGLE'))]))
def torso(o,cl,pt=1):
    o.append(lathe([(.0,.74),(.17,.76),(.255,.84),(.262,.95),(.25,1.08),(.268,1.24),(.29,1.38),(.262,1.5),(.15,1.585),(.1,1.62),(.0,1.63)],lambda P:mx(lt(cl,-.2),lt(cl,.1),ss(.8,1.5,P[:,1])+.1*nz(P,8)),seg=24,sx=1.13,sz=.86,pt=pt))
    o.append(tube([(0,1.54,0),(0,1.76,.02)],[.105,.1],SK_[0],seg=14,pt=16))
SK_=[SK]
def pack(o,BP,B2,RO,R2):
    # ransel
    k=lambda c:(lambda P:mx(lt(c,-.24),lt(c,.13),ss(.95,1.7,P[:,1])+.12*nz(P,6)))
    o+=[box(.6,.68,.32,k(BP),(0,1.24,-.45),b=.12,n=4,pt=13),box(.62,.26,.35,k(B2),(0,1.5,-.455),(.06,0,0),b=.1,n=4,pt=13),box(.4,.28,.13,k(lt(BP,-.1)),(0,1.12,-.64),b=.05,n=3,pt=13),box(.41,.08,.14,k(B2),(0,1.24,-.645),b=.035,n=3,pt=13)]
    for g in(-1,1):o+=[box(.05,.34,.03,'#8a5a30',(g*.17,1.42,-.638),b=.012,pt=13),box(.08,.07,.03,'#ffd257',(g*.17,1.3,-.655),b=.015,pt=13),box(.11,.26,.2,k(lt(BP,-.16)),(g*.33,1.1,-.44),b=.05,n=3,pt=13),tube([(g*.17,1.52,-.3),(g*.2,1.63,-.1),(g*.215,1.6,.12),(g*.225,1.42,.262),(g*.235,1.2,.27),(g*.27,1.02,.15),(g*.25,.98,-.28)],.034,'#8a5a30',seg=8,flat=.45,pt=14)]
    o+=[tube([(-.36,1.71,-.45),(0,1.71,-.45),(.36,1.71,-.45)],.105,k(RO),seg=16,k=2,pt=13),tube([(.36,1.71,-.45),(.375,1.71,-.45)],[.07,.07],R2,seg=14,k=1,pt=13),tube([(-.36,1.71,-.45),(-.375,1.71,-.45)],[.07,.07],R2,seg=14,k=1,pt=13)]
    for g in(-.2,.2):o.append(tube([(g,1.71+.112*S(q),-.45+.112*K(q)) for q in np.linspace(0,2*PI,17)],.015,'#6b3f22',seg=5,k=1,round_=False,pt=13))
    o.append(tube([(.33,1.3,-.56),(.36,1.2,-.6),(.36,1.13,-.6)],.008,'#e8e8e8',seg=5,pt=13));o.append(ball((.045,.07,.022),'#ff8a4a',(.36,1.06,-.6),seg=12,pt=13));o.append(fan([(.33,.99,-.6),(.39,.99,-.6)],[(.315,.93,-.6),(.405,.93,-.6)],'#ff8a4a',n=6,m=2,pt=13))
def hero():
    o=[];SK_[0]=SK;head(SK,o);hair='#2a1816'
    # rambut: tempurung + helai-helai
    cap=ball((.468,.47,.462),'#000000',(0,2.115,-.025),seg=30);b=bmesh.new();b.from_mesh(cap.data);bmesh.ops.delete(b,geom=[v for v in b.verts if (v.co.z>.12 and v.co.y<2.3) or(v.co.z>-.02 and v.co.y<2.12) or v.co.y<1.84],context='VERTS');b.to_mesh(cap.data);b.free();mod(cap,'SOLIDIFY',thickness=.04,offset=-1);o.append(paint(cap,lambda P:mx(lt(hair,-.1),lt(hair,.16),ss(-.4,1,S_(np.arctan2(P[:,0],P[:,2])*26+P[:,1]*6))),pt=2))
    for i in range(13):
        q=PI*.62+i/12*PI*.76*2*.835;x,z=S(q)*.44,K(q)*.43;o.append(lock((x,2.1,z-.02),(x*1.08,1.8-.05*(i%3),z*1.12-.02),.085,.55,hair,(x*.18,0,z*.2)))
    for x0,x1,y1 in((-.34,-.4,2.12),(-.22,-.28,2.2),(-.09,-.16,2.235),(.05,.0,2.22),(.19,.15,2.225),(.31,.33,2.16),(.38,.42,2.06)):zz=math.sqrt(max(0,.46**2-x0*x0));o.append(lock((x0,2.4,zz*.86),(x1,y1,math.sqrt(max(0,.49**2-x1*x1))*.97),.07,.5,hair,(0,.0,.05)))
    torso(o,'#fff0d6');legs(o,'#2c4775','#f0b93a','#6b4a1e')
    # rompi terbuka
    V='#e4572e'
    def vest(P):return mx(lt(V,-.22),lt(V,.12),ss(.85,1.5,P[:,1])+.12*nz(P,7))
    G=[]
    for r,y in cat([(.292,.83),(.3,.95),(.283,1.08),(.3,1.24),(.322,1.38),(.298,1.49),(.215,1.565),(.165,1.6)],3):
        op=.42+.35*float(ss(1.25,1.58,y));G.append([(r*1.13*S(q),y,r*.9*K(q)) for q in np.linspace(op,2*PI-op,30)])
    o.append(surf(G,vest,closed=True,mods=[('SOLIDIFY',dict(thickness=.032,offset=-1))],pt=1))
    for e in(0,-1):o.append(tube([g[e] for g in G],.022,'#ffd36e',seg=7,k=1,pt=1))
    o.append(tube(G[0],.022,'#ffd36e',seg=7,k=1,pt=1))
    for g in(-1,1):o+=[box(.15,.13,.05,lt(V,-.12),(g*.23,1.0,.245),(-.05,g*.55,0),b=.02,pt=1),box(.165,.05,.06,lt(V,.14),(g*.232,1.065,.25),(-.05,g*.55,0),b=.02,pt=1),ball(.016,'#ffd36e',(g*.25,1.055,.283),seg=8,pt=1)]
    o.append(tube([(.302*K(q)*1.05,.86+.012*S(q*2),.262*S(q)) for q in np.linspace(0,2*PI,29)],.042,'#6b3f22',seg=8,k=1,round_=False,flat=.5,pt=15));o.append(box(.12,.1,.04,'#ffd257',(0,.86,.268),b=.02,pt=15))
    o.append(tube([(.17*K(q),1.585+.03*S(q)*-1,.03+.165*S(q)) for q in np.linspace(0,2*PI,25)],.056,lambda P:mx('#b8243a','#f0596b',ss(1.53,1.64,P[:,1])),seg=10,k=1,round_=False,pt=16));o.append(ball((.05,.045,.04),'#d8344c',(.07,1.55,.2),seg=10,pt=14))
    for a in(-.02,.1):o.append(tube([(.07,1.54,.21),(.08+a*.6,1.44,.262),(.075+a,1.33,.285)],[.03,.045,.05],'#d8344c',seg=8,flat=.35,pt=14))
    arms(o,'#fff0d6',SK,'#f3ddb4')
    # topi caping anyaman
    def hat(P):
        r=np.hypot(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);k=mx('#b98a42','#f3d58c',np.clip(.55+.3*S_(a*46+np.floor(r*22)*PI)+.18*S_(r*140)+.25*(P[:,1]-2.4),0,1));k=mx_(k,hx('#c63f36'),(np.abs(r-.6)<.045)*1.);return mx_(k,hx('#8f6428'),(r>.93)*.6)
    pr=[(.985,2.335),(1.0,2.36),(.96,2.39),(.72,2.515),(.45,2.665),(.22,2.83),(.08,2.945),(.02,2.965)];ins=[(.02,2.87),(.2,2.75),(.45,2.59),(.75,2.435),(.96,2.345),(.985,2.335)]
    o.append(lathe(pr,hat,seg=52,k=4,close=False,closed=False,pt=2));o.append(lathe(ins,lambda P:mx('#6b4a22','#a57b3c',ss(2.35,2.8,P[:,1])),seg=36,k=2,close=False,closed=False,pt=2));o.append(ball((.05,.04,.05),'#8f6428',(0,2.97,0),seg=10,pt=2))
    for i in range(10):a=i*2*PI/10;o.append(tube([(.985*K(a),2.352,.985*S(a)),(.72*K(a),2.53,.72*S(a)),(.45*K(a),2.68,.45*S(a)),(.1*K(a),2.94,.1*S(a))],[.012,.013,.011,.007],'#a9793a',seg=5,k=3,pt=2))
    for g in(-1,1):o.append(tube([(g*.5,2.5,.02),(g*.485,2.15,.03),(g*.4,1.86,.1),(g*.18,1.72,.2),(0,1.69,.23)],.011,'#8c2f2a',seg=5,pt=2))
    pack(o,'#2c74c4','#4a9be8','#ff9a5a','#c9602f')
    fin('hero',o,ao=.6,dist=.45,rig=rig)
def keeper():
    o=[];sk='#dba27c';SK_[0]=sk;head(sk,o,True,'#5a2c3c');h='#5a2c3c'
    cap=ball((.47,.475,.47),'#000000',(0,2.12,-.03),seg=30);b=bmesh.new();b.from_mesh(cap.data);bmesh.ops.delete(b,geom=[v for v in b.verts if (v.co.z>.12 and v.co.y<2.32) or(v.co.z>-.02 and v.co.y<2.12) or v.co.y<1.84],context='VERTS');b.to_mesh(cap.data);b.free();mod(cap,'SOLIDIFY',thickness=.04,offset=-1);o.append(paint(cap,lambda P:mx(lt(h,-.1),lt(h,.16),ss(-.4,1,S_(np.arctan2(P[:,0],P[:,2])*26+P[:,1]*6))),pt=2))
    for x0,x1,y1 in((-.36,-.44,1.98),(-.26,-.36,2.16),(-.1,-.26,2.25),(.08,-.02,2.26),(.24,.2,2.24),(.36,.4,2.14),(.4,.45,1.98)):zz=math.sqrt(max(0,.47**2-x0*x0));o.append(lock((x0,2.42,zz*.86),(x1,y1,math.sqrt(max(0,.5**2-x1*x1))*.97),.08,.5,h,(0,0,.05)))
    o.append(fuse([ball((.2,.19,.2),h,(0,2.62,-.22),seg=16),ball((.1,.09,.1),h,(.1,2.72,-.2),seg=12)],.03,3,420,pt=2));o.append(tube([(.13*K(q),2.5+.05*S(q),-.2+.13*S(q)) for q in np.linspace(0,2*PI,17)],.03,'#ffd257',seg=7,k=1,round_=False,pt=2))
    o.append(tube([(.478*K(q),2.24+.1*max(0,S(q)),-.03+.478*S(q)) for q in np.linspace(0,2*PI,33)],.05,lambda P:mx('#ffd257','#ffffff',(S_(np.arctan2(P[:,2],P[:,0])*14)>.5)*.9),seg=8,k=1,flat=.5,up=[0,1,0],round_=False,pt=2))
    for i in range(13):
        q=PI*.62+i/12*PI*.76*2*.835;x,z=S(q)*.44,K(q)*.43;o.append(lock((x,2.08,z-.02),(x*1.04,1.76-.04*(i%3),z*1.08-.02),.09,.55,h,(x*.16,0,z*.18)))
    torso(o,'#3f9a6e');legs(o,'#6b5a8a','#b5613c','#5a3018');arms(o,'#3f9a6e',sk,'#2f7a56')
    G=[]
    for y,w in cat([(.62,.8),(.8,.85),(1.0,.8),(1.2,.72),(1.36,.55)],3):r=.31 if y>.8 else .31+.1*(.8-y);G.append([(r*1.1*S(q)*1.0,y,r*.95*K(q)) for q in np.linspace(-w,w,16)])
    o.append(surf(G,lambda P:mx_(mx('#e8dcc0','#fffaf0',ss(.7,1.3,P[:,1])),hx('#e8434c'),(np.abs(P[:,1]-.72)<.03)*1.),mods=[('SOLIDIFY',dict(thickness=.025,offset=1))],closed=True,pt=1));o.append(box(.24,.14,.03,'#fff3dc',(0,.98,.315),b=.014,pt=1))
    for g in(-1,1):o.append(tube([(g*.15,1.36,.27),(g*.17,1.55,.13),(g*.13,1.6,-.06)],.024,'#fffaf0',seg=6,flat=.5,pt=14))
    fin('keeper',o,ao=.6,dist=.45,rig=rig)
def girl():
    o=[];sk='#c98a5e';SK_[0]=sk;h='#6e2f24';head(sk,o,True,h)
    cap=ball((.468,.47,.462),'#000000',(0,2.115,-.025),seg=30);b=bmesh.new();b.from_mesh(cap.data);bmesh.ops.delete(b,geom=[v for v in b.verts if (v.co.z>.12 and v.co.y<2.3) or(v.co.z>-.02 and v.co.y<2.12) or v.co.y<1.84],context='VERTS');b.to_mesh(cap.data);b.free();mod(cap,'SOLIDIFY',thickness=.04,offset=-1);o.append(paint(cap,lambda P:mx(lt(h,-.1),lt(h,.16),ss(-.4,1,S_(np.arctan2(P[:,0],P[:,2])*26+P[:,1]*6))),pt=2))
    for i in range(11):
        q=PI*.66+i/10*PI*.68;x,z=S(q)*.44,K(q)*.43;o.append(lock((x,2.1,z-.02),(x*1.02,1.84-.03*(i%2),z*1.05-.02),.085,.55,h,(x*.12,0,z*.14)))
    for x0,x1,y1 in((-.38,-.45,2.0),(-.28,-.38,2.16),(-.12,-.27,2.23),(.05,-.06,2.25),(.2,.2,2.24),(.33,.38,2.15),(.4,.45,2.0)):zz=math.sqrt(max(0,.46**2-x0*x0));o.append(lock((x0,2.4,zz*.86),(x1,y1,math.sqrt(max(0,.49**2-x1*x1))*.97),.075,.5,h,(0,0,.05)))
    # dua kepang di depan bahu
    for g in(-1,1):
        n=26;L=[(g*(.43+.05*S(t*PI)-.09*t),2.0-.66*t,.02+.26*S(min(1,t*1.3)*PI/2)) for t in np.linspace(0,1,n)];R=[(.092-.03*t)*(1+.2*abs(S(t*PI*4.5)))for t in np.linspace(0,1,n)]
        o.append(tube(L,R,lambda P:mx(lt(h,-.12),lt(h,.2),np.clip(.5+.5*S_(P[:,1]*42+P[:,0]*30),0,1)),seg=10,k=1,pt=2));x,y,z=L[-1];o+=[ball((.07,.04,.07),'#ffd257',(x,y+.01,z),seg=10,pt=2),tube([(x,y,z),(x,y-.1,z+.01),(x-g*.01,y-.2,z+.02)],[.055,.06,.01],h,seg=8,pt=2)]
    torso(o,'#fff1dc');legs(o,'#1f8f8c','#ef6f5e','#6b2f2a');arms(o,'#fff1dc',sk,'#ffd9a8')
    D='#1f8f8c';G=[]
    for y,w in cat([(.84,2.9),(.98,2.9),(1.1,1.0),(1.25,.72),(1.38,.58)],3):
        w=min(3.05,w);r=.3 if y<1.1 else .315;G.append([(r*1.13*S(q),y,r*.9*K(q)) for q in np.linspace(-w,w,26)])
    o.append(surf(G,lambda P:mx(lt(D,-.2),lt(D,.14),ss(.85,1.4,P[:,1])+.12*nz(P,7)),mods=[('SOLIDIFY',dict(thickness=.03,offset=-1))],closed=True,pt=1));o.append(tube(G[-1],.018,lt(D,.3),seg=6,k=1,pt=1))
    o.append(box(.24,.13,.035,lt(D,.16),(0,1.17,.29),b=.02,pt=1))
    for g in(-1,1):o+=[tube([(g*.15,1.37,.285),(g*.18,1.52,.17),(g*.16,1.61,0),(g*.17,1.5,-.22)],.034,lt(D,-.05),seg=7,flat=.45,pt=14),ball((.03,.03,.016),'#ffd257',(g*.15,1.35,.31),seg=10,pt=1)]
    o.append(tube([(.17*K(q),1.585+.02*S(q)*-1,.03+.165*S(q)) for q in np.linspace(0,2*PI,25)],.045,'#ffd257',seg=9,k=1,round_=False,pt=16))
    # topi pantai: pinggiran lebar bergelombang, pita, bunga
    def hat(P):
        r=np.hypot(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);return mx('#d9ab63','#fff0c2',np.clip(.6+.28*S_(a*44+np.floor(r*22)*PI)+.18*S_(r*130),0,1))
    H=lathe([(.86,2.3),(.88,2.325),(.84,2.35),(.68,2.385),(.54,2.405),(.505,2.46),(.475,2.62),(.37,2.745),(.19,2.82),(.02,2.835)],hat,seg=48,k=4,close=False,closed=False,pt=2);I=lathe([(.02,2.79),(.3,2.715),(.44,2.59),(.485,2.4),(.67,2.35),(.84,2.305),(.86,2.3)],lambda P:mx('#8a6432','#c79a55',ss(2.3,2.8,P[:,1])),seg=36,k=2,close=False,closed=False,pt=2)
    for m in(H,I):P=co(m);r=np.hypot(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);P[:,1]+=.035*S_(a*4+.6)*np.clip((r-.55)/.3,0,1);setco(m,P);o.append(m)
    o.append(tube([(.51*K(q),2.462,.51*S(q)) for q in np.linspace(0,2*PI,33)],.055,'#ef6f5e',seg=8,k=1,round_=False,flat=.4,up=[0,1,0],pt=2))
    for i in range(6):a=i*PI/3;o.append(ball((.062,.062,.03),'#ffffff',(.36+.075*K(a),2.5+.075*S(a),.385),(0,.72,0),seg=10,pt=2))
    o.append(ball((.045,.045,.035),'#ffc93d',(.38,2.5,.41),seg=10,pt=2))
    pack(o,'#8a5fd0','#b08cf0','#ffd257','#d99a2b')
    fin('girl',o,ao=.6,dist=.45,rig=rig)
# ===== gerakan: dikunci di Blender (kurva bezier), lalu disampel =====
def clips():
    import bpy
    ar=bpy.data.armatures.new('rig');ob=bpy.data.objects.new('rig',ar);bpy.context.collection.objects.link(ob);act(ob);bpy.ops.object.mode_set(mode='EDIT');E=[]
    for n,p,a,b in BN:
        e=ar.edit_bones.new(n);e.head=a;e.tail=b
        if p>=0:e.parent=E[p]
        E.append(e)
    bpy.ops.object.mode_set(mode='POSE');RM={n:ob.data.bones[n].matrix_local.to_3x3() for n,*_ in BN};out={}
    def clip(name,L,loop,keys,cyc=None):
        ob.animation_data_clear() if ob.animation_data else None
        A=bpy.data.actions.new(name);A.use_fake_user=True;ob.animation_data_create();ob.animation_data.action=A;fps=30
        for t,po in keys:
            f=t*fps
            for n,*_ in BN:
                pb=ob.pose.bones[n];pb.rotation_mode='QUATERNION';r=[math.radians(q) for q in po.get(n,(0,0,0))];M=RM[n];R=Euler(r).to_matrix();q=(M.inverted()@R@M).to_quaternion();
                if t!=keys[0][0] and q.dot(pb.rotation_quaternion)<0:q.negate()
                pb.rotation_quaternion=q;pb.keyframe_insert('rotation_quaternion',frame=f)
            pb=ob.pose.bones['hips'];pb.location=RM['hips'].inverted()@Vector(po.get('pos',(0,0,0)));pb.keyframe_insert('location',frame=f)
        sr=15 if L>1.5 else 24;N=max(2,round(L*sr));R=[];sc=bpy.context.scene
        for i in range(N+(not loop)):
            f=i/N*L*fps;sc.frame_set(int(f),subframe=f-int(f));row=[]
            for n,*_ in BN:M=RM[n];q=(M@ob.pose.bones[n].matrix_basis.to_3x3()@M.inverted()).to_quaternion();row+=[round(v*1000) for v in(q.x,q.y,q.z,q.w)]
            p=RM['hips']@ob.pose.bones['hips'].location;R.append(row+[round(v*1000) for v in p])
        out[name]={'l':L,'p':int(loop),'f':R};print(name,len(R),flush=True)
    def P(b,**k):d=dict(b);d.update(k);return d
    ST=dict(thR=(-4,0,5),thL=(-4,0,-5),shR=(7,0,0),shL=(7,0,0),ftR=(-3,0,-5),ftL=(-3,0,5))
    I=P(ST,uaR=(-16,0,12),faR=(-52,0,0),haR=(-8,0,0),uaL=(6,0,-11),faL=(-16,0,0),haL=(-6,0,0),spine=(1,0,0),chest=(1,3,0),head=(0,-3,0))
    clip('idle',4,1,[(0,I),(1,P(I,pos=(.012,-.014,0),hips=(0,2,1.2),spine=(2,-2,-1.5),chest=(3.5,1,-1),head=(-3,8,1),uaL=(9,0,-13),faL=(-21,0,0),uaR=(-18,0,13),pack=(2,0,1))),(2,P(I,pos=(.0,.003,0),chest=(0,4,0),head=(1,2,0),uaL=(5,0,-10))),(3,P(I,pos=(-.014,-.014,0),hips=(0,-2,-1.2),spine=(2,2,1.5),chest=(3.5,5,1),head=(-2,-14,-2),uaL=(3,0,-13),faL=(-22,0,0),uaR=(-18,0,13),pack=(2,0,-1))),(4,I)])
    # lutut menekuk waktu kaki diayun ke depan, telapak rata waktu menapak
    W=[];U=[]
    for i in range(13):
        a=i/12*2*PI;s,c=S(a),K(a);kn=lambda ph,A,b:b+A*max(0,-S(ph+.42))**1.25+9*max(0,S(ph+.2))
        W.append((i/12*.72,dict(pos=(.024*s,-.05-.036*K(2*a),0),hips=(3,-8*c,3.5*s),spine=(4,6*c,-3*s),chest=(3,8*c,-1.5*s),head=(-8,-6*c,0),thR=(-9-29*c,0,2),shR=(kn(a,58,5),0,0),ftR=(5+11*c,0,0),thL=(-9+29*c,0,-2),shL=(kn(a+PI,58,5),0,0),ftL=(5-11*c,0,0),uaR=(-6+22*c,0,11),faR=(-30+10*c,0,0),haR=(-6,0,0),uaL=(-6-26*c,0,-11),faL=(-30-14*c,0,0),haL=(-8,0,0),pack=(4*K(2*a+1.2),0,3*S(a-.5)))))
        U.append((i/12*.5,dict(pos=(.02*s,-.035+.062*K(2*a-.5),.03),hips=(9,-13*c,4*s),spine=(9,10*c,-4*s),chest=(6,14*c,-2*s),head=(-19,-11*c,0),thR=(-20-45*c,0,2),shR=(kn(a,98,12),0,0),ftR=(6+10*c,0,0),thL=(-20+45*c,0,-2),shL=(kn(a+PI,98,12),0,0),ftL=(6-10*c,0,0),uaR=(-4+46*c,0,12),faR=(-82+16*c,0,0),haR=(-4,0,0),uaL=(-4-46*c,0,-12),faL=(-82-16*c,0,0),haL=(-4,0,0),pack=(9*K(2*a+.9),0,5*S(a-.5)))))
    clip('run',.5,1,U)
    clip('walk',.72,1,W)
    # megang ikan di depan dada: diam dan jalan
    HA=dict(uaR=(-34,0,-3),faR=(-60,-14,0),haR=(-4,0,0),uaL=(-34,0,3),faL=(-60,14,0),haL=(-4,0,0));HL=P(ST,**HA,spine=(-4,0,0),chest=(-4,0,0),head=(2,0,0))
    clip('hold',2.4,1,[(0,HL),(.6,P(HL,pos=(.012,-.016,0),hips=(0,3,1.4),chest=(-5,2,-1),head=(0,9,3),uaR=(-38,0,-3),uaL=(-38,0,3))),(1.2,P(HL,pos=(0,.004,0))),(1.8,P(HL,pos=(-.012,-.016,0),hips=(0,-3,-1.4),chest=(-5,-2,1),head=(0,-9,-3),uaR=(-38,0,-3),uaL=(-38,0,3))),(2.4,HL)])
    clip('carry',.72,1,[(q,P(b,**P(HA,uaR=(-34+3*S(i/6*2*PI),0,-3),uaL=(-34+3*S(i/6*2*PI),0,3)),spine=(-2,b['spine'][1]*.5,b['spine'][2]),chest=(-3,b['chest'][1]*.4,0),head=(-2,0,0))) for i,(q,b) in enumerate(W)])
    # ngangkat ikan gede di atas kepala: diam dan jalan
    HU=dict(uaR=(-158,0,18),faR=(-20,0,0),haR=(-34,0,0),uaL=(-158,0,-18),faL=(-20,0,0),haL=(-34,0,0));LF=P(ST,**HU,spine=(-2,0,0),chest=(-3,0,0),head=(3,0,0),pos=(0,-.03,0),thR=(-9,0,9),thL=(-9,0,-9),shR=(16,0,0),shL=(16,0,0),ftR=(-7,0,-9),ftL=(-7,0,9))
    clip('lift',2,1,[(0,LF),(.5,P(LF,pos=(.022,-.05,0),hips=(0,0,2.4),spine=(-2,0,-2),thR=(-13,0,9),thL=(-13,0,-9),shR=(23,0,0),shL=(23,0,0),ftR=(-10,0,-9),ftL=(-10,0,9),uaR=(-155,0,20),uaL=(-161,0,-16))),(1,LF),(1.5,P(LF,pos=(-.022,-.05,0),hips=(0,0,-2.4),spine=(-2,0,2),thR=(-13,0,9),thL=(-13,0,-9),shR=(23,0,0),shL=(23,0,0),ftR=(-10,0,-9),ftL=(-10,0,9),uaR=(-161,0,16),uaL=(-155,0,-20))),(2,LF)])
    clip('liftw',.72,1,[(q,P(b,**HU,spine=(0,b['spine'][1]*.4,b['spine'][2]),chest=(-2,b['chest'][1]*.3,0),head=(2,0,0))) for q,b in W])
    RD=P(ST,uaR=(-44,0,2),faR=(-46,0,0),haR=(-6,0,0),uaL=(-46,0,16),faL=(-58,28,0),haL=(-10,0,0),spine=(3,0,0),chest=(4,0,0),head=(4,0,0))
    clip('cast',1.35,0,[(0,I),(.16,P(I,uaR=(-60,0,10),faR=(-60,0,0),uaL=(-30,0,-6),faL=(-50,0,0),hips=(0,-10,0),spine=(4,-8,0),pos=(0,-.03,0))),(.42,P(ST,uaR=(-172,0,14),faR=(-72,0,0),haR=(-26,0,0),uaL=(-86,0,-6),faL=(-14,0,0),hips=(-4,-16,0),spine=(-11,-14,0),chest=(-12,-12,0),head=(10,24,0),pos=(0,-.02,-.07),thR=(8,0,7),shR=(16,0,0),thL=(-20,0,-5),shL=(12,0,0),pack=(6,0,0))),(.6,P(ST,uaR=(-78,0,2),faR=(-8,0,0),haR=(16,0,0),uaL=(-24,0,-16),faL=(-44,0,0),hips=(8,14,0),spine=(15,12,0),chest=(11,10,0),head=(-16,-22,0),pos=(0,-.06,.09),thR=(-2,0,6),shR=(24,0,0),thL=(-36,0,-6),shL=(34,0,0),ftL=(-6,0,0),pack=(-12,0,0))),(.82,P(RD,uaR=(-70,0,2),faR=(-22,0,0),spine=(9,5,0),pos=(0,-.03,.04),head=(-6,-6,0))),(1.35,RD)])
    clip('wait',3.2,1,[(0,RD),(.8,P(RD,pos=(.01,-.014,0),hips=(0,2,1),spine=(4.5,-1,-1),chest=(6,-1,0),head=(6,5,2),uaR=(-46,0,3),faR=(-48,0,0),pack=(2,0,0))),(1.6,P(RD,pos=(0,0,0),chest=(3,0,0),head=(2,-2,0))),(2.4,P(RD,pos=(-.012,-.014,0),hips=(0,-2,-1),spine=(4.5,1,1),chest=(6,1,0),head=(5,-9,-3),uaL=(-48,0,16),pack=(2,0,0))),(3.2,RD)])
    BT=P(RD,pos=(0,-.06,.03),thR=(-18,0,8),shR=(30,0,0),thL=(-18,0,-8),shL=(30,0,0),ftR=(-12,0,-8),ftL=(-12,0,8),uaR=(-54,0,2),faR=(-38,0,0),spine=(10,0,0),chest=(6,0,0),head=(-6,0,0))
    clip('bite',.4,1,[(0,BT),(.1,P(BT,spine=(13,2,0),uaR=(-58,0,2),head=(-9,3,0),pos=(0,-.07,.04))),(.2,P(BT,spine=(9,0,0),uaR=(-50,0,2))),(.3,P(BT,spine=(13,-2,0),uaR=(-59,0,2),head=(-9,-3,0),pos=(0,-.07,.045))),(.4,BT)])
    RL=P(ST,hips=(-9,0,0),spine=(-9,0,0),chest=(-5,0,0),head=(16,0,0),pos=(0,-.09,-.08),thR=(-32,0,9),shR=(42,0,0),ftR=(-2,0,-9),thL=(-4,0,-9),shL=(34,0,0),ftL=(-20,0,9),uaR=(-50,0,2),faR=(-66,0,0),haR=(-8,0,0))
    clip('reel',.6,1,[(i/6*.6,P(RL,uaL=(-40+9*S(i/6*2*PI),0,17+7*K(i/6*2*PI)),faL=(-78+15*K(i/6*2*PI),32,0),haL=(-10,0,14*S(i/6*2*PI)),spine=(-9+2*S(i/6*2*PI),3*K(i/6*2*PI),0),head=(16,2*S(i/6*2*PI),0),pack=(4*S(i/6*2*PI),0,0))) for i in range(7)])
    LN=P(RL,uaR=(-128,0,6),faR=(-44,0,0),uaL=(-122,0,6),faL=(-40,0,0),spine=(-15,0,0),chest=(-12,0,0),head=(-4,0,0),pos=(0,-.02,-.08),thR=(-14,0,9),shR=(18,0,0),thL=(4,0,-9),shL=(20,0,0),pack=(9,0,0))
    clip('land',.8,0,[(0,RL),(.1,P(RL,spine=(2,0,0),pos=(0,-.14,0),uaR=(-36,0,2),head=(6,0,0))),(.34,LN),(.8,P(LN,spine=(-9,0,0),chest=(-8,0,0),uaL=(-140,0,-8)))])
    SH=P(ST,uaR=(-6,0,26),faR=(-34,0,0),haR=(0,0,0),uaL=(-158,0,-14),faL=(-22,0,0),haL=(-30,0,0),spine=(-4,0,3),chest=(-6,4,3),head=(-10,-6,-4),thR=(-4,0,8),thL=(-4,0,-8),ftR=(-3,0,-8),ftL=(-3,0,8))
    clip('show',1.2,1,[(0,SH),(.3,P(SH,pos=(0,.07,0),uaL=(-172,0,-10),faL=(-10,0,0),shR=(2,0,0),shL=(2,0,0),thR=(-1,0,8),thL=(-1,0,-8),ftR=(14,0,-8),ftL=(14,0,8),pack=(-7,0,0),head=(-14,-3,-2))),(.6,P(SH,pos=(0,-.045,0),thR=(-16,0,8),thL=(-16,0,-8),shR=(28,0,0),shL=(28,0,0),ftR=(-12,0,-8),ftL=(-12,0,8),uaL=(-152,0,-16),faL=(-32,0,0),pack=(7,0,0))),(.9,P(SH,pos=(0,.05,0),uaL=(-168,0,-10),faL=(-12,0,0),shR=(2,0,0),shL=(2,0,0),thR=(-1,0,8),thL=(-1,0,-8),ftR=(10,0,-8),ftL=(10,0,8),head=(-13,-8,-6),pack=(-6,0,0))),(1.2,SH)])
    SL=P(ST,thR=(-12,0,11),thL=(-12,0,-11),shR=(20,0,0),shL=(20,0,0),ftR=(-8,0,-11),ftL=(-8,0,11),pos=(0,-.03,0),uaR=(-18,0,20),faR=(-58,0,0),uaL=(-6,0,-34),faL=(-14,0,-62),haL=(0,0,0),chest=(-3,0,0),head=(0,0,0))
    clip('sail',3,1,[(0,SL),(.75,P(SL,hips=(1,2,3),spine=(2,-2,-3),chest=(0,0,-1),head=(-1,8,0),pos=(.015,-.045,0),pack=(2,0,2))),(1.5,P(SL,pos=(0,-.028,0),spine=(-1,0,0))),(2.25,P(SL,hips=(1,-2,-3),spine=(2,2,3),chest=(0,0,1),head=(-1,-10,0),pos=(-.015,-.045,0),pack=(2,0,-2))),(3,SL)])
    KW=P(ST,uaL=(-10,0,-14),faL=(-40,0,0),uaR=(-10,0,14),faR=(-40,0,0),chest=(3,0,0))
    clip('greet',4.8,1,[(0,KW),(1,P(KW,pos=(.012,-.012,0),hips=(0,3,1.5),chest=(4,-2,-1),head=(0,10,3))),(2,KW),(2.4,P(KW,uaR=(-150,0,34),faR=(-26,0,10),chest=(-3,0,-3),head=(-4,0,-6))),(2.65,P(KW,uaR=(-150,0,34),faR=(-26,0,46),chest=(-3,0,-3),head=(-4,0,-8))),(2.9,P(KW,uaR=(-150,0,34),faR=(-26,0,6),chest=(-3,0,-3),head=(-4,0,-6))),(3.15,P(KW,uaR=(-150,0,34),faR=(-26,0,46),chest=(-3,0,-3),head=(-4,0,-8))),(3.4,P(KW,uaR=(-150,0,34),faR=(-26,0,10),chest=(-3,0,-3),head=(-4,0,-6))),(4,KW),(4.8,KW)])
    # pose foto
    V=P(ST,uaR=(-14,0,112),faR=(-6,0,34),haR=(0,0,0),uaL=(-12,0,-32),faL=(-84,34,0),haL=(-10,0,0),hips=(0,0,3),spine=(-2,0,-4),chest=(-3,-6,-3),head=(-2,8,9),thR=(-4,0,5),thL=(-10,0,-10),shL=(16,0,0),ftL=(-4,0,8))
    clip('po1',2.4,1,[(0,V),(1.2,P(V,pos=(.01,-.014,0),head=(-3,10,12),uaR=(-14,0,116),faR=(-6,0,62),chest=(-4,-6,-4))),(2.4,V)])
    HP=P(ST,uaR=(16,0,40),faR=(-34,0,-92),haR=(0,0,10),uaL=(16,0,-40),faL=(-34,0,92),haL=(0,0,-10),chest=(-7,0,0),spine=(-3,0,0),head=(-3,0,0),thR=(-4,0,10),thL=(-4,0,-10),ftR=(-3,0,-10),ftL=(-3,0,10))
    clip('po2',2.8,1,[(0,HP),(1.4,P(HP,pos=(0,.012,0),chest=(-10,2,0),head=(-6,-6,0))),(2.8,HP)])
    AW=P(ST,uaR=(-40,0,112),faR=(-8,0,22),haR=(0,0,0),uaL=(-40,0,-112),faL=(-8,0,-22),haL=(0,0,0),chest=(-10,0,0),spine=(-6,0,0),head=(-10,0,0),thR=(-6,0,10),thL=(-6,0,-10),shR=(10,0,0),shL=(10,0,0),ftR=(-4,0,-10),ftL=(-4,0,10))
    clip('po3',2,1,[(0,AW),(.5,P(AW,pos=(.012,.02,0),spine=(-6,0,-5),head=(-12,0,-4),uaR=(-40,0,120),uaL=(-40,0,-104))),(1,AW),(1.5,P(AW,pos=(-.012,.02,0),spine=(-6,0,5),head=(-12,0,4),uaR=(-40,0,104),uaL=(-40,0,-120))),(2,AW)])
    ST2=P(ST,thR=(-84,0,7),thL=(-84,0,-7),shR=(74,0,0),shL=(74,0,0),ftR=(6,0,-5),ftL=(6,0,5),uaR=(14,0,24),faR=(-20,0,0),uaL=(14,0,-24),faL=(-20,0,0),spine=(-4,0,0),chest=(2,0,0),head=(-2,6,4))
    clip('sit',2.4,1,[(0,ST2),(.6,P(ST2,shR=(52,0,0),shL=(88,0,0),head=(-3,2,1))),(1.2,P(ST2,head=(-3,-5,-4))),(1.8,P(ST2,shR=(88,0,0),shL=(52,0,0),head=(-3,-2,-1))),(2.4,ST2)])
    bpy.ops.object.mode_set(mode='OBJECT')
    with open(OUT+'/anim.pkl','wb') as f:pickle.dump({'b':[[n,p,*[round(v,4) for v in a]] for n,p,a,b in BN],'c':out},f)
if __name__=='__main__':
    reset();keeper();clips();done('hero')
