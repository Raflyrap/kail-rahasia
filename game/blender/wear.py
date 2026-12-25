# Karakter bongkar pasang: badan, wajah, rambut, dan semua pakaian. Tiap bagian mesh sendiri, digabung lagi di game.
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from hero import *
import hero as H
from mathutils.bvhtree import BVHTree
SB='#dba27c';HB='#b0b0b0'   # warna dasar kulit dan rambut, di game dikali warna pilihan pemain
TAG[21]=['hips','thR','thL'];TAG[22]=['faL'];TAG[23]=['faR'];TAG[24]=['chest'];TAG[25]=['head']
_rig=H.rig
def rig(P,pt):
    J,W=_rig(P,pt);ix=np.where(np.round(pt)==21)[0]   # rok dan ekor jubah: ikut pinggul di atas, ikut paha di bawah
    if len(ix):
        y=P[ix,1];k=ss(.92,.5,y)*.8;s=ss(-.17,.17,P[ix,0]);J[ix]=[ID['hips'],ID['thR'],ID['thL'],0];W[ix]=np.c_[1-k,k*s,k*(1-s),0*k]
    return J,W
def F_(n,o,ao=.6,**k):
    q=fin(n,o,ao=ao,dist=.45,rig=rig,**k);q.location.x+=2000;return q
def rng(c,r,n,col,rad,rot=(0,0,0),pt=2,sq=1,**k):
    R=Euler(rot).to_matrix();return tube([tuple(Vector(c)+R@Vector((r*K(q),0,r*sq*S(q)))) for q in np.linspace(0,2*PI,n)],rad,col,seg=k.pop('seg',7),k=1,round_=False,pt=pt,**k)
def scales(a,b,fy=9,fa=11):
    # pola sisik di badan / paha
    def c(P):
        an=np.arctan2(P[:,0],P[:,2]);r=np.floor(P[:,1]*fy);u=(an*fa/PI+.5*(r%2))%1-.5;v=(P[:,1]*fy)%1;d=np.hypot(u*1.7,v-1.0);k=mx(lt(a,-.12),lt(b,.1),ss(.95,.2,d));return mx_(k,lt(a,-.45),ss(.78,.92,d)*.7)
    return c
# ---------- badan
def badan():
    o=[];H.SK_[0]=SB;t=[];head(SB,t);o=[t[0],tube([(0,1.5,0),(0,1.76,.02)],[.108,.1],SB,seg=14,pt=16)];global BV
    m=t[0].data;m.calc_loop_triangles();BV=BVHTree.FromPolygons([v.co.copy() for v in m.vertices],[tuple(q.vertices) for q in m.loop_triangles]);[bpy.data.objects.remove(x) for x in t[1:]]
    F_('kpl',o)
    q=[];arms(q,'#ffffff',SB,'#ffffff');F_('lgn',[q[2],q[3],q[6],q[7]]);[bpy.data.objects.remove(q[i]) for i in(0,1,4,5)]
    o=[]
    for g,a in((1,9),(-1,11)):o.append(tube([(g*x,y,z) for x,y,z in[(.14,.88,0),(.168,.78,0),(.182,.62,.004),(.19,.46,.008),(.19,.36,0),(.19,.24,-.004),(.19,.12,0)]],[.13,.145,.13,.112,.108,.096,.088],lambda P:mx(lt(SB,-.08),lt(SB,.06),ss(.2,.8,P[:,1])),seg=14,pt=a))
    F_('kaki',o)
def zf(x,y):
    h=BV.ray_cast(Vector((x,y,2)),Vector((0,0,-1)));return (h[0].z,h[1]) if h[0] else (.3,Vector((0,0,1)))
def dot(x,y,r,c,ry=None,th=.008,seg=10,n=0,rot=0):
    # tempelan di kulit wajah: ngikutin lengkung pipi. n>0 = bintang
    V=[];L=[];m=n*2 if n else seg
    for i in range(m):
        q=i*2*PI/m+PI/2+rot;k=(1 if i%2==0 else .45) if n else 1;X=x+r*k*K(q);Yy=y+(ry or r)*k*S(q);z,_=zf(X,Yy);V.append((X,Yy,z+th))
    V.append((x,y,zf(x,y)[0]+th*1.3));return mk(V,[(i,(i+1)%m,m) for i in range(m)],c,closed=False,pt=25)
# ---------- wajah
def muka():
    ir=lambda v:np.array([v,0,v])
    def mata(kind,o):
        for g in(-1,1):
            w,h,cy,rz=[(.082,.118,2.075,0),(.09,.088,2.06,-.1),(.094,.094,2.075,.24),(.062,.088,2.07,0),(.094,.13,2.08,0)][kind]
            def ec(P):
                x,y=P[:,0]/w,P[:,1]/h;q=np.hypot(x+g*.1,(y+.02)*.92);k=np.tile(hx('#fcfcfc'),(len(P),1))
                if kind==3:return np.tile(hx('#120c12'),(len(P),1))
                R=[.78,.84,.74,1,.88][kind];k=mx_(k,ir(.42),ss(R,R-.08,q));k=mx_(k,ir(1),ss(.62,.36,np.hypot(x+g*.1,y+.4))*.9);k=mx_(k,ir(.22),ss(R-.12,R-.05,q)*(q<R)*.8)
                p=ss(.46,.38,q) if kind!=2 else ss(1,.8,np.hypot((x+g*.1)/.2,(y+.02)/.55));k=mx_(k,hx('#0a0a0a'),p);return k
            o.append(ball((w,h,.05),ec,(g*.165,cy,.376),(.02,g*.36,g*rz),seg=36,pt=17));gl=[[(.03,.05,.024,.03),(-.03,-.045,.012,.014)],[(.03,.03,.02,.02),(-.03,-.03,.01,.01)],[(.03,.035,.018,.022),(-.034,-.03,.01,.01)],[(.02,.034,.019,.024),(-.02,-.03,.009,.01)],[(.034,.055,.03,.036),(-.034,-.05,.018,.02),(-.036,.04,.011,.012)]][kind]
            for a,b,r1,r2 in gl:o.append(ball((r1,r2,.014),'#ffffff',(g*.165+a,cy+b,.426+(.004 if b>0 else 0)),seg=8,em=1,pt=17))
            q0=np.linspace(.18 if g>0 else .02,PI-(.02 if g>0 else .18),7);W,Hh,t,yy=[(.1,.128,1,2.085),(.108,.07,1.35,2.088),(.112,.1,1.2,2.085),(.076,.094,.85,2.08),(.112,.142,1.15,2.09)][kind]
            o.append(tube([(g*.165+W*K(q),yy+Hh*S(q)+(g*K(q)*.03 if kind==2 else 0)-(g*K(q)*.018 if kind==1 else 0),.4-.03*abs(K(q))*(1 if K(q)*g<0 else 2.4)) for q in q0],np.array([.007,.013,.016,.017,.016,.013,.007])*t,'#141014',seg=6,k=2,pt=18))
            if kind==2:o.append(tube([(g*.262,2.135,.352),(g*.315,2.185,.322)],[.014,.003],'#141014',seg=5,k=1,pt=18))
            if kind==4:
                for a,b in((-.55,.012),(0,.0),(.5,.01)):o.append(tube([(g*(.165+.1*a),2.225-.03*abs(a),.392),(g*(.165+.13*a),2.262-.03*abs(a),.392)],[.009,.002],'#141014',seg=5,k=1,pt=18))
    for i in range(5):o=[];mata(i,o);F_(f'mt{i}',o,ao=0)
    o=[];
    for g in(-1,1):
        for a in(0,1):o.append(tube([(g*(.262-.03*a),2.13+.035*a,.35),(g*(.31-.02*a),2.165+.05*a,.325)],[.012,.003],'#141014',seg=5,k=1,pt=18))
    F_('bulu',o,ao=0)
    Y0=[[(.075,2.265,.41),(.165,2.3,.385),(.26,2.262,.335)],[(.07,2.262,.415),(.165,2.298,.39),(.268,2.258,.338)],[(.08,2.268,.408),(.17,2.318,.38),(.262,2.272,.33)],[(.062,2.232,.418),(.16,2.29,.392),(.268,2.315,.325)],[(.11,2.29,.405),(.165,2.305,.388),(.215,2.292,.365)]];R0=[[.014,.024,.008],[.026,.038,.016],[.007,.013,.005],[.024,.026,.006],[.022,.03,.02]]
    for i in range(5):F_(f'al{i}',[tube([(g*x,y,z) for x,y,z in Y0[i]],R0[i],HB,seg=7,pt=19) for g in(-1,1)],ao=0)
    D='#5a1f1c';M=lambda L,r,c=D,**k:tube(L,r,c,seg=7,k=3,pt=20,**k)
    F_('ml0',[M([(-.095,1.888,.392),(-.05,1.862,.41),(0,1.854,.416),(.05,1.862,.41),(.095,1.888,.392)],[.008,.014,.016,.014,.008])],ao=0)
    def buka(w,h,y,c,tooth):
        V=[(w*x,y,.398+.022*(1-x*x)) for x in np.linspace(-1,1,13)]+[(w*x*.94,y-h*sqrt_(1-x*x),.392+.024*(1-x*x)) for x in np.linspace(1,-1,13)];o=[mk(V+[(0,y-h*.4,.424)],[(i,(i+1)%26,26) for i in range(26)],c,closed=False,pt=20),M(V[:13],.0085)]
        o.append(M(V[13:],.0085));
        if tooth:o.append(surf([[(w*.86*x,y-.004-(d*h*.34*sqrt_(1-(x*.9)**2)),.43+.016*(1-x*x)) for x in np.linspace(-1,1,11)] for d in(0,1)],'#fffdf6',closed=False,pt=20))
        return o
    sqrt_=lambda v:max(0,v)**.5
    F_('ml1',buka(.1,.075,1.895,'#8e2f35',1),ao=0)
    F_('ml2',[M([(g*.085,1.884,.396),(g*.045,1.858,.412),(0,1.884,.418)],[.008,.013,.01]) for g in(-1,1)],ao=0)
    F_('ml3',[M([(-.09,1.886,.393),(-.04,1.866,.411),(.04,1.866,.411),(.09,1.886,.393)],[.008,.014,.014,.008]),surf([[(.035+x*.036*(1 if t<.7 else .72),1.866-.062*t,.418+.012*S(t*2.6)+.006*(1-abs(x))) for x in(-1,-.5,0,.5,1)] for t in(0,.35,.7,1)],lambda P:mx('#ff9aa2','#e8566a',ss(1.80,1.86,P[:,1])),closed=False,pt=20)],ao=0)
    F_('ml4',[M([(-.1,1.878,.39),(-.04,1.86,.411),(.04,1.866,.411),(.1,1.905,.39)],[.008,.014,.015,.009]),mk([(.04,1.864,.424),(.066,1.876,.42),(.05,1.836,.428)],[(0,1,2)],'#ffffff',closed=False,pt=20)],ao=0)
    r=random.Random(4);fr=[(g*(.2+.03*i+.012*r.random()),1.965+.035*((i+j)%2)+.03*j+.01*r.random()) for g in(-1,1) for i in range(4) for j in range(2)]+[(-.03,2.02),(.035,2.03)]
    F_('wj1',[dot(x,y,.009,'#8f4a2c') for x,y in fr],ao=0)
    def plester():
        G=[[(x,2.005+y,zf(x,2.005+y)[0]+.012) for x in np.linspace(-.1,.1,9)] for y in(-.028,-.01,.01,.028)];return [surf(G,lambda P:mx_(np.tile(hx('#f7dcae'),(len(P),1)),hx('#fff6e0'),(np.abs(P[:,0])<.036)*1.),closed=False,pt=25)]+[dot(x,y,.004,'#d9a866',th=.018) for x in(-.07,.07) for y in(1.995,2.015)]
    F_('wj2',plester(),ao=0)
    def ombak():
        o=[]
        for g in(-1,1):
            for j,c in enumerate(('#2fb7e8','#ffffff')):
                P=[(g*(.2+.11*t),1.965-.035*j+.014*S(t*3*PI)) for t in np.linspace(0,1,13)];o.append(tube([(x,y,zf(x,y)[0]+.002) for x,y in P],[.003]+[.0105]*11+[.003],c,seg=6,k=1,flat=.6,pt=25))
        return o
    F_('wj3',ombak(),ao=0)
    F_('wj4',[dot(-.25,1.975,.036,'#ffd257',n=5),dot(-.31,2.02,.02,'#7fe8ff',n=5),dot(-.195,1.945,.015,'#ff9ad0',n=5),dot(.25,1.975,.036,'#ffd257',n=5),dot(.31,2.02,.02,'#7fe8ff',n=5),dot(.195,1.945,.015,'#ff9ad0',n=5)],ao=0)
# ---------- rambut
def kap(r=(.468,.47,.462),c=(0,2.115,-.025),lo=1.84,ear=2.12):
    p=ball(r,'#000000',c,seg=30);b=bmesh.new();b.from_mesh(p.data);bmesh.ops.delete(b,geom=[v for v in b.verts if (v.co.z>.12 and v.co.y<2.3) or(v.co.z>-.02 and v.co.y<ear) or v.co.y<lo],context='VERTS');b.to_mesh(p.data);b.free();mod(p,'SOLIDIFY',thickness=.04,offset=-1)
    return paint(p,lambda P:mx(lt(HB,-.14),lt(HB,.2),ss(-.4,1,S_(np.arctan2(P[:,0],P[:,2])*26+P[:,1]*6))),pt=2)
def poni(L,r=.07,out=.49):
    q=[]
    for x0,x1,y1 in L:zz=math.sqrt(max(0,.46**2-x0*x0));q.append(lock((x0,2.4,zz*.86),(x1,y1,math.sqrt(max(0,out**2-x1*x1))*.97),r,.5,HB,(0,0,.05)))
    return q
def blk(n,a0,w,y0,y1,k=1.06,r=.088):
    q=[]
    for i in range(n):
        t=a0+i/(n-1)*(2*PI-2*a0);x,z=S(t)*.44,K(t)*.43;q.append(lock((x,2.1,z-.02),(x*k,y1-w*(i%3),z*(k+.03)-.02),r,.55,HB,(x*.16,0,z*.18)))
    return q
def rambut():
    F_('rb0',[kap()]+blk(13,PI*.62,.05,2.1,1.8,1.08,.085)+poni([(-.34,-.4,2.12),(-.22,-.28,2.2),(-.09,-.16,2.235),(.05,0,2.22),(.19,.15,2.225),(.31,.33,2.16),(.38,.42,2.06)]))
    o=[kap()]+blk(11,PI*.66,.03,2.1,1.84,1.02,.085)+poni([(-.38,-.45,2.0),(-.28,-.38,2.16),(-.12,-.27,2.23),(.05,-.06,2.25),(.2,.2,2.24),(.33,.38,2.15),(.4,.45,2.0)],.075)
    for g in(-1,1):
        n=26;L=[(g*(.43+.05*S(t*PI)-.09*t),2.0-.66*t,.02+.26*S(min(1,t*1.3)*PI/2)) for t in np.linspace(0,1,n)];R=[(.092-.03*t)*(1+.2*abs(S(t*PI*4.5)))for t in np.linspace(0,1,n)];o.append(tube(L,R,lambda P:mx(lt(HB,-.2),lt(HB,.25),np.clip(.5+.5*S_(P[:,1]*42+P[:,0]*30),0,1)),seg=10,k=1,pt=2));x,y,z=L[-1];o+=[ball((.07,.04,.07),'#ffd257',(x,y+.01,z),seg=10,pt=2),tube([(x,y,z),(x,y-.1,z+.01),(x-g*.01,y-.2,z+.02)],[.055,.06,.01],HB,seg=8,pt=2)]
    F_('rb1',o)
    # bob: helm rambut mulus, ujung melengkung ke dalam
    G=[]
    for y,r in cat([(2.36,.455),(2.2,.49),(2.02,.515),(1.88,.515),(1.79,.475),(1.76,.42)],3):G.append([(r*S(q),y-.02*K(q*2),r*.98*K(q)-.03) for q in np.linspace(.92,2*PI-.92,34)])
    o=[kap(),surf(G,lambda P:mx(lt(HB,-.2),lt(HB,.22),np.clip(.45+.3*S_(np.arctan2(P[:,0],P[:,2])*34)+.45*np.exp(-((P[:,1]-2.16)/.06)**2),0,1)),closed=False,mods=[('SOLIDIFY',dict(thickness=.055,offset=-1))],pt=2)]+poni([(-.36,-.38,2.15),(-.25,-.27,2.19),(-.13,-.14,2.205),(0,0,2.21),(.13,.14,2.205),(.25,.27,2.19),(.36,.38,2.15)],.08)
    for g in(-1,1):o.append(tube([(g*.4,2.36,.2),(g*.475,2.1,.16),(g*.46,1.86,.16),(g*.4,1.78,.16)],[.05,.075,.065,.015],lambda P:mx(lt(HB,-.1),lt(HB,.2),ss(1.8,2.3,P[:,1])),seg=8,flat=.6,pt=2))
    F_('rb2',o)
    # jabrik: sisi pendek, atas berdiri miring
    o=[kap((.458,.455,.452),lo=1.9,ear=2.08)];r=random.Random(3)
    for i in range(26):
        a=i*2.4;d=.36*math.sqrt((i+.5)/26);x,z=d*S(a),d*K(a)-.02;y=2.1+math.sqrt(max(0,.46**2-x*x-z*z));o.append(lock((x,y-.05,z),(x*1.45+.05,y+.2+.09*r.random()-.3*d,z*1.25+.12),.095,.7,HB,(0,.05,-.02)))
    for x in(-.3,-.18,-.05,.09,.22,.33):o.append(lock((x,2.38,.32),(x*1.15+.05,2.36+.05*r.random(),.55-.5*abs(x)),.08,.6,HB,(0,.07,.05)))
    F_('rb3',o)
    # ekor kuda panjang
    o=[kap()]+blk(9,PI*.7,.02,2.1,1.92,1.0,.09)+poni([(-.4,-.47,1.9),(-.3,-.41,2.12),(-.16,-.32,2.22),(.02,-.12,2.26),(.18,.14,2.26),(.31,.36,2.18),(.4,.47,1.9)],.078)+[rng((0,2.38,-.42),.1,15,'#ff6a48',.034,(1.1,0,0)),ball((.13,.12,.12),HB,(0,2.42,-.45),seg=12,pt=2)]
    for g,l in((0,1),(-.09,.88),(.09,.9)):o.append(tube([(g*.4,2.42,-.48),(g,2.4,-.68),(g*1.4,2.08,-.8),(g*1.5,1.78,-.84),(g*1.2,2.36-l*.98,-.76)],[.09,.12,.115,.085,.008],lambda P:mx(lt(HB,-.2),lt(HB,.22),np.clip(.5+.4*S_(P[:,0]*70+P[:,1]*8),0,1)),seg=9,k=4,flat=.8,pt=2,sway=lambda P:.32*ss(2.3,1.4,P[:,1])))
    F_('rb4',o)
# ---------- baju
def lengan(o,c,long=0,cuff=None,r=0,f=None):
    f=f or(lambda P:mx(lt(c,-.18),lt(c,.12),ss(.9,1.5,P[:,1])+.12*nz(P,9)))
    for g,a,b in((1,3,4),(-1,6,7)):
        X=lambda P:[(g*x,y,z) for x,y,z in P];o.append(tube(X([(.24,1.5,-.01),(.352,1.47,0),(.41,1.3,0),(.432,1.14,0),(.44,1.06,0)]),[.125+r,.128+r,.113+r,.11+r,.115+r],f,seg=16,pt=a))
        if long:o.append(tube(X([(.43,1.16,0),(.441,1.06,0),(.452,.97,0),(.457,.925,0)]),[.108+r,.106+r,.1+r,.098+r],f,seg=14,pt=b))
        y=.93 if long else 1.045;x=.457 if long else .44
        if cuff is not None:o.append(rng((g*x,y,0),.1+r if long else .122+r,19,cuff,.03,pt=b,seg=8))
def badanb(o,f,r=0,seg=28,hem=None):
    o.append(lathe([(.0,.86),(.17,.865),(.272+r,.885),(.28+r,.93),(.262+r,1.08),(.272+r,1.24),(.294+r,1.38),(.264+r,1.5),(.15,1.585),(.1,1.62),(.0,1.63)],f,seg=seg,k=4,sx=1.13,sz=.88,pt=1))
    if hem is not None:o.append(rng((0,.905,0),(.285+r)*1.13,31,hem,.028,pt=1,sq=.88/1.13,seg=8))
def baju():
    V='#e4572e';o=[]
    def tr(o):o.append(lathe([(.0,.74),(.17,.76),(.255,.84),(.262,.95),(.25,1.08),(.268,1.24),(.29,1.38),(.262,1.5),(.15,1.585),(.1,1.62),(.0,1.63)],lambda P:mx(lt(o_c,-.2),lt(o_c,.1),ss(.8,1.5,P[:,1])+.1*nz(P,8)),seg=24,sx=1.13,sz=.86,pt=1))
    o_c='#fff0d6';tr(o);vest=lambda P:mx(lt(V,-.22),lt(V,.12),ss(.85,1.5,P[:,1])+.12*nz(P,7));G=[]
    for r,y in cat([(.292,.83),(.3,.95),(.283,1.08),(.3,1.24),(.322,1.38),(.298,1.49),(.215,1.565),(.165,1.6)],3):op=.42+.35*float(ss(1.25,1.58,y));G.append([(r*1.13*S(q),y,r*.9*K(q)) for q in np.linspace(op,2*PI-op,30)])
    o.append(surf(G,vest,closed=True,mods=[('SOLIDIFY',dict(thickness=.032,offset=-1))],pt=1))
    for e in(0,-1):o.append(tube([g[e] for g in G],.022,'#ffd36e',seg=7,k=1,pt=1))
    o.append(tube(G[0],.022,'#ffd36e',seg=7,k=1,pt=1))
    for g in(-1,1):o+=[box(.15,.13,.05,lt(V,-.12),(g*.23,1.0,.245),(-.05,g*.55,0),b=.02,pt=1),box(.165,.05,.06,lt(V,.14),(g*.232,1.065,.25),(-.05,g*.55,0),b=.02,pt=1),ball(.016,'#ffd36e',(g*.25,1.055,.283),seg=8,pt=1)]
    o.append(tube([(.302*K(q)*1.05,.86+.012*S(q*2),.262*S(q)) for q in np.linspace(0,2*PI,29)],.042,'#6b3f22',seg=8,k=1,round_=False,flat=.5,pt=15));o.append(box(.12,.1,.04,'#ffd257',(0,.86,.268),b=.02,pt=15));lengan(o,'#fff0d6',cuff='#f3ddb4');F_('bj0m',o)
    o=[];o_c='#fff1dc';tr(o);D='#1f8f8c';G=[]
    for y,w in cat([(.84,2.9),(.98,2.9),(1.1,1.0),(1.25,.72),(1.38,.58)],3):w=min(3.05,w);r=.3 if y<1.1 else .315;G.append([(r*1.13*S(q),y,r*.9*K(q)) for q in np.linspace(-w,w,26)])
    o+=[surf(G,lambda P:mx(lt(D,-.2),lt(D,.14),ss(.85,1.4,P[:,1])+.12*nz(P,7)),mods=[('SOLIDIFY',dict(thickness=.03,offset=-1))],closed=True,pt=1),tube(G[-1],.018,lt(D,.3),seg=6,k=1,pt=1),box(.24,.13,.035,lt(D,.16),(0,1.17,.29),b=.02,pt=1)]
    for g in(-1,1):o+=[tube([(g*.15,1.37,.285),(g*.18,1.52,.17),(g*.16,1.61,0),(g*.17,1.5,-.22)],.034,lt(D,-.05),seg=7,flat=.45,pt=14),ball((.03,.03,.016),'#ffd257',(g*.15,1.35,.31),seg=10,pt=1)]
    lengan(o,'#fff1dc',cuff='#ffd9a8');F_('bj0f',o)
    # hoodie ombak
    A='#3d9be0'
    def hc(P):
        a=np.arctan2(P[:,0],P[:,2]);k=mx(lt(A,-.2),lt(A,.12),ss(.85,1.55,P[:,1])+.1*nz(P,8));w=1.17+.03*S_(a*8);k=mx_(k,hx('#ffffff'),ss(.055,.04,np.abs(P[:,1]-w)));return mx_(k,hx('#ff7a5c'),ss(.03,.018,np.abs(P[:,1]-w+.1)))
    o=[];badanb(o,hc,.012,44,lt(A,-.22));lengan(o,A,1,lt(A,-.22),.008);o.append(tube([(.2*S(q),1.6-.05*K(q),.03-.02+.19*K(q)) for q in np.linspace(0,2*PI,25)],[.05+.045*(1-K(q))/2 for q in np.linspace(0,2*PI,25)],lambda P:mx(lt(A,-.2),lt(A,.15),ss(1.5,1.7,P[:,1])),seg=10,k=1,round_=False,pt=14))
    o+=[ball((.2,.17,.12),lambda P:mx(lt(A,-.25),lt(A,.05),ss(-.15,.15,P[:,1])),(0,1.53,-.24),seg=16,pt=14),box(.3,.15,.05,lt(A,-.1),(0,1.0,.245),b=.024,n=3,pt=1)]
    for g in(-1,1):o+=[tube([(g*.06,1.545,.225),(g*.07,1.45,.27),(g*.066,1.36,.285)],.011,'#ffffff',seg=6,pt=14),ball((.016,.022,.016),'#ff7a5c',(g*.066,1.345,.288),seg=8,pt=14)]
    F_('bj1',o)
    # jaket kapten
    A='#1d2f5e';E='#ffc93d';o=[];badanb(o,lambda P:mx_(mx(lt(A,-.22),lt(A,.12),ss(.85,1.55,P[:,1])+.1*nz(P,8)),hx('#fffaf0'),((np.abs(P[:,0])<(P[:,1]-1.34)*.6)&(P[:,2]>0))*1.),.016,44,E);lengan(o,A,1,E,.01)
    G=[[(r*1.1*S(q),y,r*.92*K(q)) for q in np.linspace(1.9,2*PI-1.9,20)] for y,r in((.93,.285),(.84,.315),(.74,.34))]
    for g in(-1,1):
        o.append(tube([(g*.02,1.33,.29),(g*.1,1.46,.262),(g*.16,1.58,.15)],[.012,.055,.03],lt(A,.16),seg=8,flat=.35,pt=14));o+=[ball((.024,.024,.014),E,(g*.095,y,z),seg=10,pt=1) for y,z in((1.3,.275),(1.19,.262),(1.08,.252),(.97,.262))]
        o.append(box(.17,.045,.17,E,(g*.335,1.605,-.01),(0,0,-g*.28),b=.02,n=3,pt=3 if g>0 else 6))
        for i in range(7):o.append(tube([(g*(.405+.01*(i%2)),1.585,-.08+.024*i),(g*.425,1.52,-.08+.024*i)],[.011,.013],lt(E,-.12),seg=5,k=1,pt=3 if g>0 else 6))
    o+=[tube([(.135*S(q),1.6,.02+.135*K(q)) for q in np.linspace(.5,2*PI-.5,21)],.048,lambda P:mx(A,lt(A,.12),ss(1.55,1.65,P[:,1])),seg=8,k=1,flat=.5,up=[0,1,0],pt=14),tube([(.14*S(q),1.645,.02+.14*K(q)) for q in np.linspace(.5,2*PI-.5,21)],.012,E,seg=6,k=1,pt=14)]
    o.append(tube([(-.21,1.5,.2),(-.1,1.4,.3),(.02,1.365,.31),(.14,1.41,.295)],[.014]*4,E,seg=6,pt=14));F_('bj2',o)
    # zirah karang
    A='#12797a';B='#35c9b0';C='#ff6f6a';o=[];badanb(o,scales(A,B,11,13),.012,64,C);lengan(o,A,1,C,.006,scales(A,B,11,5));N=13
    G=[[((.03+.235*t)*S(a)*1.0,1.06+.4*t*K(a)*(1)+.0,.27+.075*S(t*PI*.62)-.17*(t*S(a))**2+(.014 if i%2 else -.006)*t) for i,a in enumerate(np.linspace(-1.12,1.12,N))] for t in np.linspace(0,1,6)]
    o.append(surf(G,lambda P:mx('#ff8f7a','#ffe3cf',ss(1.05,1.5,P[:,1])),closed=False,mods=[('SOLIDIFY',dict(thickness=.03,offset=0))],pt=24));o+=[ball((.055,.062,.04),'#8dfff0',(0,1.1,.325),seg=14,em=.55,pt=24),rng((0,1.1,.318),.066,17,'#ffd257',.014,(PI/2,0,0),24)]
    for g,t in((1,3),(-1,6)):
        G=[[(g*(.33+.17*u*S(a)*1.0+.02),1.5+.13*S(u*PI/2)*K(a)*.0+.12*math.sqrt(max(0,1-u*u))+(.012 if i%2 else 0)*u,.19*u*K(a)) for i,a in enumerate(np.linspace(0,2*PI,20,endpoint=False))] for u in np.linspace(.05,1,6)]
        o.append(surf(G,lambda P:mx('#ff6f6a','#ffd8bf',ss(1.48,1.62,P[:,1])),cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.03,offset=0))],pt=t))
        for a,l in((-.1,.17),(.07,.13)):o.append(tube([(g*.42,1.58,a),(g*.5,1.66+l*.3,a*1.2),(g*.52,1.66+l,a*1.5)],[.034,.024,.006],'#ff8f8a',seg=7,pt=t))
    F_('bj3',o)
    # jubah jantung palung (secret)
    A='#101a3d';B='#263a86';E='#4dffe0'
    def jc(P):
        a=np.arctan2(P[:,0],P[:,2]);k=mx(lt(A,-.1),B,ss(.85,1.6,P[:,1])+.15*nz(P,6));return mx_(k,hx(E),urat(P))
    def urat(P):a=np.arctan2(P[:,0],P[:,2]);return ss(.06,.02,np.abs(S_(a*3+3.2*S_(P[:,1]*7))*.22))*ss(1.62,1.45,P[:,1])
    o=[];b=[];badanb(b,jc,.014,72);paint(b[0],jc,em=lambda P:urat(P)*.75,pt=1);o+=b;lengan(o,A,1,None,.012)
    for g,t in((1,4),(-1,7)):o+=[rng((g*.457,.93,0),.118,19,E,.017,pt=t,em=.7),rng((g*.444,1.03,0),.124,19,'#ffd257',.014,pt=t)]
    G=[]
    for i,t in enumerate(np.linspace(0,1,8)):G.append([((.17+.2*t+.05*t*t)*S(q),1.55+(.34+.1*K((q-PI)*3))*t,-.02+(.17+.15*t)*K(q)) for q in np.linspace(1.25,2*PI-1.25,24)])
    o+=[surf(G,lambda P:mx(lt(A,-.1),lt(B,.2),ss(1.55,1.95,P[:,1])),closed=False,mods=[('SOLIDIFY',dict(thickness=.024,offset=0))],pt=24),tube(G[-1],.018,E,seg=6,k=1,em=.8,pt=24)]
    G=[]   # ekor jubah
    for t in np.linspace(0,1,10):y=.94-.62*t;r=.285+.17*t;G.append([(r*1.12*S(q),y-.05*t*abs(S(q*5)),r*.95*K(q)) for q in np.linspace(.75,2*PI-.75,50)])
    sw=lambda P:.3*ss(.8,.3,P[:,1])
    o+=[surf(G,lambda P:mx_(mx(lt(A,-.15),B,ss(.95,.35,P[:,1])),hx(E),.0*P[:,0]),closed=False,mods=[('SOLIDIFY',dict(thickness=.018,offset=0))],pt=21,sway=sw),tube(G[-1],.017,E,seg=6,k=1,em=.8,pt=21,sway=sw)]
    for e in(0,-1):o.append(tube([g[e] for g in G],.014,'#ffd257',seg=6,k=1,pt=21,sway=sw))
    o+=[ball((.075,.085,.05),lambda P:mx('#16c9b8','#eafffb',ss(-.06,.06,P[:,1])),(0,1.3,.29),seg=18,em=.8,pt=24),rng((0,1.3,.29),.1,21,'#ffd257',.018,(PI/2,0,0),24),rng((0,.93,0),.335,31,'#ffd257',.026,pt=15,sq=.8)]
    for i in range(4):a=i*PI/2+PI/4;o.append(tube([(.1*K(a),1.3+.1*S(a),.29),(.17*K(a),1.3+.17*S(a),.27)],[.022,.004],'#ffd257',seg=6,k=1,pt=24))
    for g,t in((1,3),(-1,6)):
        for dz,l,r in((0,.3,.055),(-.1,.2,.042),(.1,.19,.042)):o.append(tube([(g*.36,1.55,dz),(g*(.4+l*.25),1.55+l*.62,dz*1.5),(g*(.42+l*.42),1.55+l,dz*1.7)],[r,r*.8,.004],lambda P:mx('#1fb8c9','#dffff8',ss(1.55,1.85,P[:,1])),seg=5,k=1,em=.5,pt=t))
        o.append(ball((.15,.075,.17),lambda P:mx(A,lt(B,.12),ss(-.07,.07,P[:,1])),(g*.355,1.545,0),(0,0,-g*.4),seg=16,pt=t))
    F_('bj4',o)
# ---------- celana dan rok
def pants(o,f,hi=1,r=0,f2=None):
    o.append(lathe([(.0,.7),(.13,.71),(.235+r,.78),(.268+r,.86),(.268+r,.95),(.2,.97),(0,.97)],f2 or f,seg=30,k=3,sx=1.13,sz=.88,pt=15))
    L=[(.13,.9,0),(.168,.8,0),(.185,.62,.005),(.19,.46,.01),(.19,.38,0),(.19,.28,0),(.19,.14,0)];R=[.165,.176,.156,.138,.122,.104,.1]
    for g,a in((1,9),(-1,11)):o.append(tube([(g*x,y,z) for x,y,z in L],[q+r*(i<4) for i,q in enumerate(R)],f,seg=18,k=4,pt=a))
def celana():
    kain=lambda c:(lambda P:mx(lt(c,-.22),lt(c,.14),ss(.35,.95,P[:,1])+.14*nz(P,8)))
    for s,c in(('m','#2c4775'),('f','#1f8f8c')):o=[];pants(o,kain(c));F_('cl0'+s,o)
    A='#ff7a4a'
    def bunga(P):
        k=kain(A)(P);a=np.arctan2(P[:,2],np.where(np.abs(P[:,0])>.05,P[:,0]-np.sign(P[:,0])*.18,P[:,0]));u=(a*2.2)%1-.5;v=(P[:,1]*8+.5*np.floor(a*2.2))%1-.5;k=mx_(k,hx('#fff3c9'),ss(.34,.26,np.hypot(u,v)));return mx_(k,hx('#ff4f7a'),ss(.14,.09,np.hypot(u,v)))
    o=[lathe([(.0,.7),(.13,.71),(.235,.78),(.27,.86),(.27,.95),(.2,.97),(0,.97)],kain(A),seg=34,sx=1.13,sz=.88,pt=15)]
    for g,a in((1,9),(-1,11)):o+=[tube([(g*x,y,z) for x,y,z in[(.13,.9,0),(.172,.8,0),(.19,.66,.005),(.195,.55,.008)]],[.168,.184,.186,.19],bunga,seg=34,k=6,round_=False,pt=a),rng((g*.195,.55,.008),.186,21,'#fff3c9',.02,pt=a)]
    o+=[tube([(g*.02,.92,.24),(g*.05,.86,.262),(g*.045,.79,.262)],.012,'#ffffff',seg=6,pt=15) for g in(-1,1)];F_('cl1',o)
    W='#f4f1e8';E='#ffc93d';o=[];pants(o,kain(W),r=.006)
    for g,a in((1,9),(-1,11)):
        o.append(tube([(g*x,y,0) for x,y in((.3,.88),(.352,.78),(.348,.62),(.335,.46),(.316,.36))],.021,E,seg=6,flat=.5,up=[0,0,1],pt=a));o+=[box(.11,.12,.05,lt(W,-.12),(g*.32,.7,.09),(0,g*1.1,0),b=.018,pt=a),box(.12,.045,.055,lt(W,-.03),(g*.325,.75,.095),(0,g*1.1,0),b=.016,pt=a)]
    o+=[rng((0,.93,0),.31,29,'#5a3820',.03,pt=15,sq=.79),box(.12,.09,.04,E,(0,.93,.262),b=.018,pt=15)];F_('cl2',o)
    A='#12797a';B='#35c9b0';C='#ff6f6a';f=scales(A,B,12,6);o=[];pants(o,f,r=.004,f2=scales(A,B,12,13))
    for g,a in((1,9),(-1,11)):
        G=[[(g*.188+.1*u*S(q),.47+.1*u*K(q),.15+.05*math.sqrt(max(0,1-u*u))+(.008 if i%2 else 0)*u-.05*(u*S(q))**2) for i,q in enumerate(np.linspace(0,2*PI,18,endpoint=False))] for u in(.05,.4,.7,1)];o.append(surf(G,lambda P:mx('#ff6f6a','#ffe0cc',ss(.38,.56,P[:,1])),cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.022,offset=0))],pt=a))
        o.append(fan([(g*.34,.84,-.02),(g*.35,.7,-.02),(g*.335,.56,-.02)],[(g*.47,.88,-.1),(g*.5,.7,-.14),(g*.44,.52,-.1)],C,'#ffd9c2',n=9,m=3,pt=a,nrm=(0,0,1)))
    F_('cl3',o)
    A='#101a3d';B='#263a86';E='#4dffe0'
    def gr(P):a=np.arctan2(P[:,2],P[:,0]-np.sign(P[:,0])*.18);return ss(.09,.03,np.abs(((P[:,1]*3.2+a/(2*PI))%1)-.5))*(P[:,1]<.78)*(P[:,1]>.2)
    f=lambda P:mx_(mx(lt(A,-.1),B,ss(.2,.95,P[:,1])),hx(E),gr(P));o=[];pants(o,f,r=.002)
    for q in o:paint(q,f,em=lambda P:gr(P)*.75,pt=15 if q is o[0] else 9 if co(q)[:,0].mean()>0 else 11)
    o+=[rng((0,.93,0),.31,29,'#ffd257',.026,pt=15,sq=.79),ball((.05,.05,.03),E,(0,.93,.265),seg=12,em=.8,pt=15)];F_('cl4',o)
def daleman(o,c):
    for g,a in((1,9),(-1,11)):o.append(tube([(g*.13,.9,0),(g*.165,.8,0),(g*.18,.66,.004)],[.16,.166,.15],c,seg=14,round_=False,pt=a))
def rokb(prof,f,n=60,wv=0,wn=12,pt=21,th=.016,**k):
    A=cat(prof,4);y0,y1=A[0][0],A[-1][0];G=[[((r+wv*((y0-y)/(y0-y1))*K(q*wn))*1.12*S(q),y,(r+wv*((y0-y)/(y0-y1))*K(q*wn))*.95*K(q)) for q in np.linspace(0,2*PI,n,endpoint=False)] for y,r in A]
    return surf(G,f,cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=th,offset=0))],pt=pt,**k),G[-1]
def rok():
    def lip(c,h=None,y=.0):
        def f(P):
            a=np.arctan2(P[:,0]/1.12,P[:,2]/.95);k=mx(lt(c,-.24),lt(c,.16),np.clip(.55+.4*K_(a*18)+.1*nz(P,6),0,1));return mx_(k,hx(h),(np.abs(P[:,1]-y)<.022)*1.) if h else k
        return f
    A='#e4574f';o=[rokb([(.97,.262),(.9,.285),(.75,.35),(.58,.405),(.5,.425)],lip(A,'#fff6e6',.56),108,.02,18)[0],rng((0,.95,0),.302,29,lt(A,-.2),.026,pt=15,sq=.85)];daleman(o,'#2a2f45');F_('rk0',o)
    o=[];cs=['#ff9ac0','#ffc2d9','#fff0f5']
    for i,(y,r) in enumerate(((.97,.262),(.83,.32),(.69,.365))):
        q,e=rokb([(y,r),(y-.08,r+.05),(y-.17,r+.075)],lambda P,c=cs[i]:mx(lt(c,-.2),lt(c,.1),np.clip(.5+.45*K_(np.arctan2(P[:,0],P[:,2])*13),0,1)),78,.022,13);o.append(q)
    for i in range(9):
        a=i*2*PI/9;x,z,y=.41*S(a),.35*K(a),.77-.13*(i%2);o+=[ball((.028,.028,.02),'#ffffff',(x+.03*K(b)*K(a),y+.03*S(b),z-.03*K(b)*S(a)),(0,a,0),seg=6,pt=21) for b in np.linspace(0,2*PI,5,endpoint=False)]+[ball(.018,'#ffc93d',(x*1.04,y,z*1.04),seg=6,pt=21)]
    o+=[rng((0,.95,0),.302,29,'#ff5f94',.03,pt=15,sq=.85),ball((.07,.045,.03),'#ff5f94',(.05,.95,.27),(0,0,.4),seg=8,pt=15),ball((.07,.045,.03),'#ff5f94',(-.05,.95,.27),(0,0,-.4),seg=8,pt=15)];daleman(o,'#7a3a58');F_('rk1',o)
    N='#1d2f5e';E='#ffc93d';q,e=rokb([(.97,.265),(.88,.3),(.72,.36),(.56,.405)],lip(N),100,.014,18);o=[q];e.append(e[0]);o.append(tube(e,.018,E,seg=6,k=1,pt=21));o.append(rokb([(.66,.355),(.56,.385),(.47,.42)],lambda P:mx('#d9dcea','#ffffff',np.clip(.5+.5*K_(np.arctan2(P[:,0],P[:,2])*16),0,1)),96,.02,16)[0])
    o+=[rng((0,.95,0),.306,29,'#5a3820',.03,pt=15,sq=.85),box(.12,.09,.04,E,(0,.95,.275),b=.018,pt=15)]
    for g in(-1,1):o+=[ball((.024,.024,.014),E,(g*.09,y,.29+.055*(i+1)),seg=9,pt=21) for i,y in enumerate((.84,.74,.65))]
    daleman(o,'#141d3a');F_('rk2',o)
    f0=scales('#12797a','#35c9b0',12,15);q,e=rokb([(.97,.262),(.88,.292),(.72,.335),(.58,.36)],f0,110);o=[q]
    for i in range(12):
        a=i*2*PI/12;b=.24;L=.2 if i%2 else .27;P=lambda t,u,r:(r*1.12*S(a+t*b),.6-u,r*.95*K(a+t*b));o.append(fan([P(-1,0,.352),P(0,0,.36),P(1,0,.352)],[P(-.7,L*.8,.44),P(0,L,.47),P(.7,L*.8,.44)],'#ff6f6a' if i%2 else '#35c9b0','#ffe0cc',n=7,m=4,wave=.008,nrm=(S(a),0,K(a)),pt=21,sway=lambda P:.18*ss(.55,.3,P[:,1])))
    o+=[rng((0,.95,0),.302,29,'#ffd257',.026,pt=15,sq=.85),ball((.05,.055,.03),'#8dfff0',(0,.95,.27),seg=12,em=.5,pt=15)];daleman(o,'#0c4a50');F_('rk3',o)
    E='#4dffe0';uw=lambda P:ss(.12,.04,np.abs(S_(np.arctan2(P[:,0],P[:,2])*6)))
    f1=lambda P:mx_(mx('#1a2766','#5a6fe8',ss(.95,.5,P[:,1])),hx('#a8fff2'),uw(P)*.8);q,e=rokb([(.97,.262),(.9,.33),(.78,.405),(.64,.44),(.56,.43)],f1,108,.012,12,em=lambda P:.12+.5*uw(P)*ss(.95,.6,P[:,1]));o=[q];e.append(e[0]);o.append(tube(e,.02,E,seg=7,k=1,pt=21,em=.85))
    for i in range(16):
        a=i*2*PI/16+.1;r=.415;l=.3+.1*(i%3);o.append(tube([((r+.03*S(t*7+i))*1.12*S(a+.07*S(t*6+i)),.57-l*t,(r+.03*S(t*7+i))*.95*K(a+.07*S(t*6+i))) for t in np.linspace(0,1,8)],np.linspace(.024,.005,8),['#4dffe0','#8f8bff','#ff9ae0'][i%3],seg=6,k=2,flat=.5,em=.7,pt=21,sway=lambda P:.42*ss(.6,.2,P[:,1])))
    o+=[rng((0,.95,0),.302,29,'#ffd257',.026,pt=15,sq=.85)];daleman(o,'#101a3d');F_('rk4',o)
# ---------- sepatu
def bot(o,g,b,boot,sole,h=.38,cuff=None,toe=None,f=None,em=0,sol=1):
    L=[tube([(g*.19,h,0),(g*.19,h*.68,0),(g*.19,.13,0)],[.138,.122,.125],boot,seg=14)] if h>.25 else [tube([(g*.19,h,-.01),(g*.19,.12,0)],[.128,.128],boot,seg=14)]
    L+=[ball((.125,.105,.21),boot,(g*.195,.115,.09),seg=18),ball((.12,.11,.12),boot if toe is None else toe,(g*.195,.12,.17),seg=14)];q=fuse(L,.024,4,900,pt=b);P=co(q);P[:,1]=np.maximum(P[:,1],.045);setco(q,P);c0=attr(q.data,'col',4)[:,:3].copy()
    paint(q,f or(lambda P:np.clip(c0*(.78+.4*ss(0,.4,P[:,1]))[:,None],0,1)),pt=b);o.append(q)
    if cuff is not None:o.append(rng((g*.19,h+.005,0),.142,19,cuff,.027,pt=b,seg=8))
    if sol:
        so=[[(g*.195+.133*K(q)*(1+.08*S(q)),y,.095+.222*S(q)) for q in np.linspace(0,2*PI,24,endpoint=False)] for y in(0,.052)];o.append(surf(so,sole,cv=True,cap=True,pt=b,em=em,mods=[('BEVEL',dict(width=.014,segments=2,limit_method='ANGLE'))]))
def sepatu():
    S2=((1,10),(-1,12))
    for s,c,d in(('m','#f0b93a','#6b4a1e'),('f','#ef6f5e','#6b2f2a')):
        o=[];[bot(o,g,b,c,d,cuff=lt(c,.3),f=lambda P,c=c:mx_(mx(lt(c,-.2),lt(c,.2),ss(.0,.4,P[:,1])),lt(c,-.35),.6*np.exp(-((P[:,1]-.19-.25*P[:,2])/.012)**2))) for g,b in S2];F_('sp0'+s,o)
    o=[];A='#2f8fe0'
    for g,b in S2:
        bot(o,g,b,A,'#ffffff',h=.2,toe='#ffffff');o.append(tube([(g*.19,.33,0),(g*.19,.2,-.005)],[.112,.115],'#ffffff',seg=14,round_=False,pt=b));o.append(rng((g*.19,.215,-.008),.122,17,lt(A,-.2),.022,pt=b))
        for i in range(3):o.append(tube([(g*.195-.06,.222-.022*i,.105+.045*i),(g*.195,.24-.022*i,.11+.045*i),(g*.195+.06,.222-.022*i,.105+.045*i)],.0115,'#ffffff',seg=6,pt=b))
        for s in(-1,1):o.append(tube([(g*.195+s*.127,.1,-.03),(g*.195+s*.134,.135,.04),(g*.195+s*.131,.1,.09),(g*.195+s*.124,.13,.15)],[.006,.016,.016,.005],'#ff7a5c',seg=6,flat=.6,pt=b))
    F_('sp1',o);o=[];A='#6a3d24'
    for g,b in S2:
        bot(o,g,b,A,'#2c1a10',h=.4,toe=lt(A,-.18));o.append(lathe([(.135,.355),(.158,.37),(.168,.42),(.155,.455),(.13,.45)],lt(A,.2),seg=20,close=False,closed=False,pt=b));tf(o[-1],(g*.19,0,0));o+=[rng((g*.19,.25,.0),.13,19,lt(A,-.35),.022,pt=b),box(.075,.075,.03,'#ffc93d',(g*.19,.25,.135),b=.014,pt=b),rng((g*.19,.45,0),.157,19,'#ffc93d',.012,pt=b),box(.26,.05,.06,'#2c1a10',(g*.195,.03,-.07),b=.014,pt=b)]
    F_('sp2',o);o=[];A='#12797a'
    for g,b in S2:
        bot(o,g,b,A,'#ff6f6a',h=.38,cuff='#ff6f6a',f=lambda P:mx_(mx('#0f6266','#35c9b0',ss(.05,.38,P[:,1])),hx('#ffb8a8'),ss(.2,.27,P[:,2])))
        for s in(-1,1):o.append(fan([(g*.19+s*.115,.34,-.05),(g*.19+s*.12,.26,-.05),(g*.19+s*.115,.18,-.05)],[(g*.19+s*.27,.42,-.16),(g*.19+s*.29,.29,-.2),(g*.19+s*.22,.17,-.18)],'#ff6f6a','#ffe0cc',n=9,m=3,pt=b,nrm=(0,0,1)))
        o+=[ball((.03,.03,.02),'#fff6ea',(g*.19,.3,.13),seg=10,em=.15,pt=b)]
    F_('sp3',o);o=[];A='#101a3d';E='#4dffe0'
    for g,b in S2:
        bot(o,g,b,A,E,h=.4,cuff='#ffd257',em=.8,f=lambda P:mx('#0c1430','#2f47a0',ss(.05,.42,P[:,1])))
        o+=[tube([(g*.195-.1,.15,.2),(g*.195,.19,.27),(g*.195+.1,.15,.2)],.013,E,seg=6,em=.8,pt=b),ball((.035,.045,.02),E,(g*.19,.3,.13),seg=12,em=.8,pt=b)]
        for j,(l,u) in enumerate(((.34,.3),(.27,.12),(.2,-.03))):o.append(tube([(g*.31,.27-.03*j,-.04),(g*(.33+l*.45),.3+u*.5-.03*j,-.14),(g*(.33+l),.3+u-.02*j,-.24)],[.026,.05,.004],lambda P:mx('#2be0c0','#eafffb',ss(.3,.6,np.abs(P[:,0]))),seg=7,k=4,flat=.28,up=[0,0,1],em=.75,pt=b,sway=lambda P:.25*ss(.33,.6,np.abs(P[:,0]))))
    F_('sp4',o)
# ---------- tas
def tali(o,c,bz=-.28):
    for g in(-1,1):o.append(tube([(g*.17,1.52,-.3),(g*.2,1.63,-.1),(g*.215,1.6,.12),(g*.225,1.42,.272),(g*.235,1.2,.28),(g*.27,1.02,.17),(g*.25,.98,bz)],.034,c,seg=8,flat=.45,pt=14))
def tas():
    for s,a in(('m',('#2c74c4','#4a9be8','#ff9a5a','#c9602f')),('f',('#8a5fd0','#b08cf0','#ffd257','#d99a2b'))):o=[];pack(o,*a);F_('ts0'+s,o)
    A='#5bb84a';o=[];tali(o,'#3f7f36');k=lambda c:(lambda P:mx(lt(c,-.22),lt(c,.14),ss(-.35,.35,P[:,1])))
    o+=[ball((.36,.36,.22),k(A),(0,1.28,-.46),seg=26,pt=13),ball((.25,.23,.1),lambda P:mx('#d5efa8','#f4ffd9',ss(-.2,.2,P[:,1])),(0,1.2,-.62),seg=20,pt=13)]
    for g in(-1,1):o+=[ball((.115,.115,.1),k(lt(A,.1)),(g*.18,1.62,-.5),seg=14,pt=13),ball((.082,.085,.05),'#ffffff',(g*.18,1.63,-.575),seg=14,pt=13),ball((.04,.05,.02),'#141014',(g*.175,1.62,-.622),seg=10,pt=13),ball(.013,'#ffffff',(g*.165,1.645,-.642),seg=6,em=.8,pt=13),ball((.05,.03,.015),'#ff9a9a',(g*.25,1.39,-.645),seg=8,pt=13),ball((.09,.13,.07),k(lt(A,-.08)),(g*.33,1.05,-.5),(0,0,g*.4),seg=12,pt=13)]
    o+=[tube([(-.13,1.4,-.675),(-.05,1.355,-.69),(.05,1.355,-.69),(.13,1.4,-.675)],[.008,.014,.014,.008],'#2f5f28',seg=6,pt=13),tube([(-.05,1.66,-.4),(0,1.75,-.4),(.05,1.66,-.4)],.022,'#3f7f36',seg=7,pt=13)];F_('ts1',o)
    A='#8a5528';E='#ffc93d';o=[];tali(o,'#5a3820');w=lambda P:mx(lt(A,-.28),lt(A,.18),np.clip(.5+.4*S_(P[:,1]*60)+.3*nz(P,5),0,1))
    o+=[box(.74,.42,.36,w,(0,1.14,-.47),b=.03,n=2,pt=13)];G=[[(x,1.36+.2*S(q),-.47+.185*K(q)) for q in np.linspace(0,PI,14)] for x in(-.37,-.2,0,.2,.37)];o.append(surf(G,w,cap=True,pt=13))
    for x in(-.3,.3):o+=[box(.07,.45,.39,E,(x,1.14,-.47),b=.018,pt=13),tube([(x,1.36+.205*S(q),-.47+.19*K(q)) for q in np.linspace(0,PI,13)],.036,E,seg=6,k=1,flat=.5,up=[1,0,0],pt=13)]
    o+=[box(.78,.05,.4,E,(0,1.345,-.47),b=.016,pt=13),box(.16,.17,.05,lt(E,.15),(0,1.3,-.665),b=.025,pt=13),ball((.022,.03,.012),'#2c1a10',(0,1.3,-.695),seg=8,pt=13)]
    r=random.Random(2)
    for i in range(9):o.append(lathe([(0,-.012),(.045,-.012),(.045,.012),(0,.012)],lt(E,r.random()*.3),seg=12,k=1,pt=13));tf(o[-1],(-.24+.06*i,1.375+.02*r.random(),-.66),(1.2+r.random()*.6,0,r.random()))
    F_('ts2',o);o=[];tali(o,'#12797a')
    n=90;L=[];R=[]
    for i in range(n):t=i/(n-1);a=t*5.2*PI;r=.36*math.exp(-1.9*(1-t))*1.0;L.append((.1-.0-(r*.72)*K(a+.6),1.24+(r*.72)*S(a+.6),-.5));R.append(r*.43)
    o.append(tube(L,R,lambda P:mx_(mx('#fff2dc','#ffd9b8',ss(1,1.6,P[:,1])),hx('#d8604a'),ss(.1,.5,S_(np.arctan2(P[:,1]-1.24,P[:,0]-.1)*13+np.hypot(P[:,0]-.1,P[:,1]-1.24)*18))*.85),seg=18,k=1,pt=13))
    x,y,z=L[-1];o+=[ball((.115,.05,.13),'#8dfff0',(x,y-.0,z),(0,0,0),seg=14,em=.5,pt=13)]
    for i in range(6):a=i*1.05+.4;o.append(tube([(.1+.38*K(a),1.24+.38*S(a),-.5),(.1+.5*K(a+.1),1.24+.5*S(a+.1),-.52)],[.034,.006],'#ff6f6a',seg=6,k=1,pt=13))
    F_('ts3',o)
    # sayap manta (secret)
    E='#4dffe0';o=[];tali(o,'#1a2766')
    def wn(P):
        d=np.abs(P[:,0])/1.25;return mx_(mx('#101a3d','#3f58d8',ss(.05,.95,d)),hx(E),ss(.055,.02,np.abs(((d*4.2+P[:,1]*.9)%1)-.5))*ss(.12,.3,d)*.85)
    for g in(-1,1):
        G=[]
        for t in np.linspace(0,1,17):
            x=.1+1.15*t;top=1.62+.42*S(t*PI*.8)-.12*t;bot_=1.0-.02*S(t*PI)+.62*t**1.6;z=-.42-.34*S(t*PI*.55);G.append([(g*x,bot_+(top-bot_)*u,z-.09*S(u*PI)) for u in np.linspace(0,1,9)])
        sw=lambda P:.62*ss(.15,1.2,np.abs(P[:,0]));o.append(surf(G,wn,closed=False,mods=[('SOLIDIFY',dict(thickness=.035,offset=0))],pt=13,sway=sw,em=lambda P:.6*ss(.055,.02,np.abs(((np.abs(P[:,0])/1.25*4.2+P[:,1]*.9)%1)-.5))*ss(.12,.3,np.abs(P[:,0])/1.25)))
        o+=[tube([p[0] for p in G]+[p for p in G[-1][1:]],.02,E,seg=6,k=1,em=.85,pt=13,sway=sw),tube([p[-1] for p in G],.024,'#8f8bff',seg=6,k=1,em=.6,pt=13,sway=sw)]
        o.append(tube([(g*.1,1.72,-.42),(g*.16,1.86,-.4),(g*.12,1.98,-.36)],[.055,.045,.01],'#263a86',seg=8,pt=13))
    o+=[ball((.17,.36,.13),lambda P:mx('#0c1430','#2f47a0',ss(-.3,.3,P[:,1])),(0,1.38,-.46),seg=18,pt=13),ball((.09,.1,.06),lambda P:mx('#16c9b8','#ffffff',ss(-.08,.08,P[:,1])),(0,1.42,-.575),seg=14,em=.85,pt=13),rng((0,1.42,-.575),.115,21,'#ffd257',.018,(PI/2,0,0),13),tube([(0,1.06,-.5),(0,.8,-.66),(.03,.55,-.7),(0,.3,-.62)],[.05,.035,.02,.004],E,seg=7,k=4,em=.5,pt=13,sway=lambda P:.6*ss(1,.3,P[:,1]))];F_('ts4',o)
# ---------- topi
def topi():
    def hat(P):
        r=np.hypot(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);k=mx('#b98a42','#f3d58c',np.clip(.55+.3*S_(a*46+np.floor(r*22)*PI)+.18*S_(r*140)+.25*(P[:,1]-2.4),0,1));k=mx_(k,hx('#c63f36'),(np.abs(r-.6)<.045)*1.);return mx_(k,hx('#8f6428'),(r>.93)*.6)
    pr=[(.985,2.335),(1.0,2.36),(.96,2.39),(.72,2.515),(.45,2.665),(.22,2.83),(.08,2.945),(.02,2.965)];ins=[(.02,2.87),(.2,2.75),(.45,2.59),(.75,2.435),(.96,2.345),(.985,2.335)]
    o=[lathe(pr,hat,seg=52,k=4,close=False,closed=False,pt=2),lathe(ins,lambda P:mx('#6b4a22','#a57b3c',ss(2.35,2.8,P[:,1])),seg=36,k=2,close=False,closed=False,pt=2),ball((.05,.04,.05),'#8f6428',(0,2.97,0),seg=10,pt=2)]
    for i in range(10):a=i*2*PI/10;o.append(tube([(.985*K(a),2.352,.985*S(a)),(.72*K(a),2.53,.72*S(a)),(.45*K(a),2.68,.45*S(a)),(.1*K(a),2.94,.1*S(a))],[.012,.013,.011,.007],'#a9793a',seg=5,k=3,pt=2))
    for g in(-1,1):o.append(tube([(g*.5,2.5,.02),(g*.485,2.15,.03),(g*.4,1.86,.1),(g*.18,1.72,.2),(0,1.69,.23)],.011,'#8c2f2a',seg=5,pt=2))
    F_('tp0m',o)
    hat=lambda P:mx('#d9ab63','#fff0c2',np.clip(.6+.28*S_(np.arctan2(P[:,2],P[:,0])*44+np.floor(np.hypot(P[:,0],P[:,2])*22)*PI)+.18*S_(np.hypot(P[:,0],P[:,2])*130),0,1));o=[]
    A=lathe([(.86,2.3),(.88,2.325),(.84,2.35),(.68,2.385),(.54,2.405),(.505,2.46),(.475,2.62),(.37,2.745),(.19,2.82),(.02,2.835)],hat,seg=48,k=4,close=False,closed=False,pt=2);I=lathe([(.02,2.79),(.3,2.715),(.44,2.59),(.485,2.4),(.67,2.35),(.84,2.305),(.86,2.3)],lambda P:mx('#8a6432','#c79a55',ss(2.3,2.8,P[:,1])),seg=36,k=2,close=False,closed=False,pt=2)
    for m in(A,I):P=co(m);r=np.hypot(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);P[:,1]+=.035*S_(a*4+.6)*np.clip((r-.55)/.3,0,1);setco(m,P);o.append(m)
    o.append(rng((0,2.462,0),.51,33,'#ef6f5e',.055,flat=.4,up=[0,1,0],seg=8))
    for i in range(6):a=i*PI/3;o.append(ball((.062,.062,.03),'#ffffff',(.36+.075*K(a),2.5+.075*S(a),.385),(0,.72,0),seg=10,pt=2))
    o.append(ball((.045,.045,.035),'#ffc93d',(.38,2.5,.41),seg=10,pt=2));F_('tp0f',o)
    # topi ember, ada lambang ikan
    A='#3fae8a';kn=lambda P:mx(lt(A,-.22),lt(A,.16),ss(2.25,2.85,P[:,1])+.1*nz(P,14))
    o=[lathe([(.74,2.2),(.755,2.215),(.73,2.24),(.6,2.34),(.525,2.42),(.51,2.5),(.485,2.66),(.44,2.78),(.36,2.835),(.02,2.85)],kn,seg=44,k=4,close=False,closed=False,pt=2),lathe([(.02,2.81),(.34,2.79),(.45,2.66),(.485,2.44),(.6,2.32),(.74,2.2)],lt(A,-.35),seg=34,k=2,close=False,closed=False,pt=2),rng((0,2.45,0),.522,33,'#fff3d6',.036,flat=.4,up=[0,1,0],seg=8)]
    for r,y in((.68,2.275),(.63,2.31),(.485,2.69)):o.append(rng((0,y+.008,0),r,33,lt(A,-.3),.006,seg=5))
    o+=[ball((.085,.055,.02),'#ff8a4a',(0,2.585,.515),(-.12,0,0),seg=14,pt=2),fan([(-.075,2.6,.512),(-.075,2.57,.514)],[(-.135,2.635,.5),(-.135,2.535,.505)],'#ff8a4a',n=6,m=2,wave=.004,pt=2),ball(.011,'#141014',(.045,2.595,.532),seg=6,pt=2)];F_('tp1',o)
    # topi kapten
    N='#1d2f5e';E='#ffc93d';o=[lathe([(.5,2.36),(.515,2.38),(.515,2.52),(.53,2.54),(.62,2.64),(.635,2.69),(.59,2.74),(.4,2.79),(.02,2.81)],lambda P:mx_(mx('#d9dde8','#ffffff',ss(2.5,2.8,P[:,1])),hx(N),(P[:,1]<2.53)*1.),seg=44,k=5,close=False,closed=False,pt=2),rng((0,2.535,0),.525,35,E,.016),rng((0,2.375,0),.515,35,E,.014)]
    P=co(o[0]);P[:,1]+=.1*np.clip(P[:,2]+.1,-.4,.6)*ss(2.5,2.7,P[:,1]);setco(o[0],P);G=[[((.5+.2*t)*S(q)*(1-.0*t),2.385-.1*t*t-.045*t,(.5+.24*t)*K(q)) for q in np.linspace(-.95,.95,22)] for t in np.linspace(0,1,6)]
    for i in range(6):
        for j,q in enumerate(np.linspace(-.95,.95,22)):x,y,z=G[i][j];t=i/5;w=K(q/.95*PI/2)**.5;G[i][j]=((.5+.24*t*w)*S(q),2.385-.11*t*w,(.5+.24*t*w)*K(q))
    o+=[surf(G,lambda P:mx('#0c1226','#33406b',ss(.5,.75,P[:,2])),closed=False,mods=[('SOLIDIFY',dict(thickness=.024,offset=0))],pt=2),tube(G[-1],.013,E,seg=6,k=1,pt=2)]
    z=.545;o+=[rng((0,2.725,z+.05),.026,13,E,.011,(PI/2,0,0),2),tube([(0,2.7,z+.05),(0,2.56,z+.035)],.014,E,seg=6,k=1,pt=2),tube([(-.045,2.68,z+.045),(.045,2.68,z+.045)],.011,E,seg=6,k=1,pt=2),tube([(-.075,2.61,z+.03),(-.045,2.57,z+.035),(0,2.553,z+.04),(.045,2.57,z+.035),(.075,2.61,z+.03)],[.006,.014,.016,.014,.006],E,seg=6,pt=2)]
    F_('tp2',o)
    # mahkota karang
    C='#ff6f6a';o=[rng((0,2.36,-.01),.5,35,lambda P:mx('#e0504f','#ff9a88',np.clip(.5+.5*S_(np.arctan2(P[:,2],P[:,0])*14),0,1)),.04,(.1,0,0),seg=9)];r=random.Random(8)
    for i in range(11):
        a=PI/2+(i-5)*.42;h=.42-.055*abs(i-5);x,z=.5*K(a),.5*S(a);X=lambda k,y,d=0:((x*k+d*S(a)),2.36+y-.05*(S(a)-1)*0,z*k-d*K(a));o.append(tube([X(1,0),X(1.03,h*.5,.02),X(1.1,h,-.01)],[.04,.032,.012],C if i%2 else '#ff9a7a',seg=7,pt=2))
        for s in(-1,1):o.append(tube([X(1.02,h*.4),X(1.07,h*.62,s*.07),X(1.1,h*.82,s*.085)],[.026,.022,.008],C if i%2 else '#ff9a7a',seg=6,pt=2))
        if i%2==0:o.append(ball(.036,'#fff6ea',X(1.07,.03),seg=10,em=.15,pt=2))
    o+=[ball((.06,.075,.035),'#8dfff0',(0,2.4,.52),seg=14,em=.55,pt=2),rng((0,2.4,.515),.075,17,'#ffd257',.014,(PI/2,0,0),2)];F_('tp3',o)
    # ubur-ubur cahaya duduk di kepala (secret)
    E='#4dffe0';ub=lambda P:ss(.12,.04,np.abs(S_(np.arctan2(P[:,0],P[:,2])*5)));bl=lambda P:mx_(mx('#5a6fe8','#c9d4ff',ss(2.4,3.0,P[:,1])),hx('#eafffb'),ub(P)*.8)
    G=[];
    for y,r in cat([(3.02,.02),(3.0,.2),(2.9,.4),(2.72,.545),(2.52,.6),(2.42,.585)],4):t=(3.02-y)/.6;G.append([((r+.02*t*K(q*10))*S(q),y-.0,(r+.02*t*K(q*10))*K(q)-.01) for q in np.linspace(0,2*PI,60,endpoint=False)])
    o=[surf(G,bl,cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.03,offset=-1))],em=lambda P:.22+.4*ub(P),pt=2)];e=G[-1]+[G[-1][0]];o.append(tube(e,.026,E,seg=7,k=1,em=.85,pt=2))
    for i in range(18):
        a=i*2*PI/18+.17
        if K(a)>.55:continue
        l=.55+.2*(i%3)+.15*(K(a)<-.2);o.append(tube([((.57+.05*S(t*8+i)-.02*t)*S(a+.08*S(t*6+i)),2.42-l*t,(.57+.05*S(t*8+i))*K(a+.08*S(t*6+i))-.02-.06*t) for t in np.linspace(0,1,9)],np.linspace(.03,.005,9),['#4dffe0','#9f9bff','#ff9ae0'][i%3],seg=6,k=2,flat=.45,em=.7,pt=2,sway=lambda P:.5*ss(2.4,1.8,P[:,1])))
    for i in range(5):a=i*2*PI/5;o.append(ball((.035,.035,.02),'#fff2a8',(.44*S(a),2.86,.44*K(a)),seg=8,em=1,pt=2))
    F_('tp4',o)
# ---------- aksesoris
AX=(PI-.0,0,0)
def tangan():
    W=lambda y,r,c,rad,pt=22,x=-.4595,**k:rng((x,y,0),r,19,c,rad,(0,0,.08),pt,**k);y=.86
    o=[tube([(-.4595+(.082+.008*S(q*9))*K(q),y+.012*K(q*9),(.082+.008*S(q*9))*S(q)) for q in np.linspace(0,2*PI,55)],.016,'#d9a45a',seg=6,k=1,round_=False,pt=22),W(y+.028,.082,'#e4574f',.012),ball(.026,'#3dc9d8',(-.546,y,.0),seg=10,pt=22),ball(.02,'#fff3d6',(-.54,y,.045),seg=8,pt=22),ball(.02,'#fff3d6',(-.54,y,-.045),seg=8,pt=22)];F_('tg0',o)
    def jam(st,bz,dl,hd,rr=.058,em=0,gem=None):
        o=[];S3=surf([[(-.4595+.086*K(q),y+h,.086*S(q)) for q in np.linspace(0,2*PI,22,endpoint=False)] for h in(-.026,.026)],st,cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.018,offset=1))],pt=22);o.append(S3);x=-.556
        o+=[lathe([(0,-.018),(rr,-.018),(rr*1.02,.008),(rr*.86,.016),(0,.016)],bz,seg=20,k=2,pt=22),lathe([(0,0),(rr*.82,0),(rr*.8,.006),(0,.006)],dl,seg=20,k=1,pt=22,em=em)];tf(o[-2],(x,y,0),(0,0,PI/2));tf(o[-1],(x-.014,y,0),(0,0,PI/2));X=x-.024
        o+=[tube([(X,y,0),(X,y+rr*.5,rr*.18)],.005,hd,seg=5,k=1,pt=22,em=em),tube([(X,y,0),(X,y+rr*.1,-rr*.62)],.0045,hd,seg=5,k=1,pt=22,em=em),ball(.013,bz,(x,y,rr*1.1),seg=6,pt=22)]
        for i in range(12):a=i*PI/6;o.append(ball(.0052 if i%3 else .008,hd if not gem else gem,(X+.004,y+rr*.68*S(a),rr*.68*K(a)),seg=5,pt=22,em=em))
        return o
    F_('tg1',jam('#22303c','#ff8a3a','#f4fbff','#12202c',.062));o=jam('#ffc93d','#ffdf80','#1d2f5e','#fff2c0',.06)
    for i in range(14):a=i*2*PI/14;
    for q in np.linspace(.5,2*PI-.5,15):o.append(box(.012,.056,.022,'#d99a1e',(-.4595-.097*K(q),y,.097*S(q)),(0,q,0),b=.004,pt=22))
    F_('tg2',o);o=[]
    for s,t in((-1,22),(1,23)):
        o.append(rng((s*.4595,y,0),.09,25,lambda P:mx('#e0504f','#ffa890',np.clip(.5+.5*S_(np.arctan2(P[:,2],P[:,0]-s*.46)*9),0,1)),.026,(0,0,-s*.08),t))
        for i in range(8):a=i*PI/4;o.append(tube([(s*.4595+.1*K(a),y,.1*S(a)),(s*.4595+.145*K(a),y+.03,.145*S(a))],[.018,.005],'#ff8f8a',seg=5,k=1,pt=t))
        o+=[ball((.03,.045,.045),'#8dfff0',(s*.56,y+.005,0),seg=12,em=.55,pt=t),rng((s*.4595,y+.045,0),.084,19,'#ffd257',.01,(0,0,-s*.08),t)]
    F_('tg3',o);E='#4dffe0';o=jam('#101a3d','#ffd257','#1a4a8a','#eafffb',.072,.8,'#4dffe0')
    for r,a in((.125,.35),(.155,-.5)):o.append(rng((-.4595,y,0),r,31,E if a>0 else '#9f9bff',.008,(a,0,.3*a),22,em=.9,seg=6))
    for i in range(5):a=i*1.26;o.append(ball(.014,'#fff2a8',(-.4595+.15*K(a),y+.05*S(a*2),.15*S(a)),seg=6,em=1,pt=22))
    F_('tg4',o)
def kaca():
    gg=lambda c,r=.014:[tube([(g*.27,2.09,.43),(g*.4,2.1,.28),(g*.475,2.09,.02),(g*.485,2.05,-.08)],r,c,seg=6,pt=2) for g in(-1,1)]
    def ln(g,w,h,z=.455,n=2.,cy=2.07,ry=.34):R=Euler((0,g*ry,0)).to_matrix();return [tuple(Vector((g*.168,cy,z))+R@Vector((w*np.sign(K(q))*abs(K(q))**(2/n),h*np.sign(S(q))*abs(S(q))**(2/n),0))) for q in np.linspace(0,2*PI,33)]
    br=lambda c,r=.013,y=2.09:tube([(-.052,y,.476),(0,y+.022,.486),(.052,y,.476)],r,c,seg=6,pt=2)
    F_('kc0',[tube(ln(g,.128,.138),.013,'#c98a2e',seg=7,k=1,round_=False,pt=2) for g in(-1,1)]+[br('#c98a2e')]+gg('#c98a2e',.01))
    o=gg('#1a1420',.02)+[br('#1a1420',.02,2.1)]
    for g in(-1,1):L=ln(g,.135,.108,n=2.8);c=Vector((g*.168,2.07,.468));o+=[mk(L[:-1]+[tuple(c)],[(i,(i+1)%32,32) for i in range(32)],lambda P:mx('#ff9a4a','#3a1f5a',ss(1.97,2.13,P[:,1])),closed=False,pt=2),tube(L,.017,'#1a1420',seg=7,k=1,round_=False,pt=2),tube([(g*.1,2.13,.485),(g*.14,2.06,.482)],.007,'#ffffff',seg=5,k=1,pt=2,em=.4)]
    F_('kc1',o)
    A='#ff8a2a';L=[];cy=2.075
    for q in np.linspace(0,2*PI,49):x=.29*np.sign(K(q))*abs(K(q))**.75;y=cy+.165*np.sign(S(q))*abs(S(q))**.75-(.045*math.exp(-(x/.06)**2) if S(q)<0 else 0)*-1;L.append((x,y,.47-.75*x*x))
    o=[tube(L,.034,A,seg=9,k=1,round_=False,pt=2),tube([(x*.92,cy+(y-cy)*.88,z+.022) for x,y,z in L],.01,'#ffffff',seg=6,k=1,round_=False,pt=2),surf([[(.482*S(q)*1.0,2.09+h,.475*K(q)-.02) for q in np.linspace(.72,2*PI-.72,34)] for h in(-.03,.03)],'#22303c',closed=False,mods=[('SOLIDIFY',dict(thickness=.022,offset=1))],pt=2)]
    o.append(tube([(.44,1.84,.32),(.53,1.92,.16),(.545,2.2,.1),(.54,2.55,.08),(.5,2.7,.06)],[.03,.034,.034,.034,.036],lambda P:mx_(np.tile(hx('#22303c'),(len(P),1)),hx(A),(P[:,1]>2.56)*1.),seg=10,pt=2));F_('kc2',o)
    o=[br('#ff6f6a',.024)]
    for g in(-1,1):
        o+=[tube(ln(g,.135,.142),.032,lambda P:mx('#e0504f','#ffb09a',ss(1.92,2.22,P[:,1])),seg=8,k=1,round_=False,flat=.6,pt=2)]
        for a,l in((.15,.17),(.6,.2),(1.05,.14)):x,y=.168+.15*K(a),2.07+.155*S(a);o.append(tube([(g*x,y,.44-.35*(x-.168)),(g*(x+l*.5*K(a)),y+l*.5*S(a)+.02,.38-.9*l*K(a)*.6),(g*(x+l*.8*K(a)),y+l*S(a)+.04,.36-1.1*l*K(a))],[.03,.022,.006],'#ff8f7a',seg=6,pt=2))
        o.append(ball((.026,.03,.016),'#8dfff0',(g*.3,2.0,.395),seg=8,em=.5,pt=2))
    F_('kc3',o)
    E='#4dffe0';G=[[(.525*S(q),2.075+h*(1-.32*abs(q/1.25)**2)+.02*abs(q),.53*K(q)-.03) for q in np.linspace(-1.25,1.25,40)] for h in(-.1,-.05,0,.05,.1)]
    st=lambda P:np.maximum(ss(.022,.01,np.abs(P[:,1]-2.075-.02*S_(P[:,0]*22))),0)
    o=[surf(G,lambda P:mx_(mx('#1a2766','#7f6bff',ss(-.45,.45,P[:,0])),hx('#eafffb'),st(P)),closed=False,mods=[('SOLIDIFY',dict(thickness=.024,offset=1))],em=lambda P:.3+.55*st(P),pt=2),tube(G[0],.014,E,seg=6,k=1,em=.9,pt=2),tube(G[-1],.014,E,seg=6,k=1,em=.9,pt=2)]
    for g in(-1,1):
        o+=[ball((.05,.085,.09),'#ffd257',(g*.5,2.08,.1),seg=12,pt=2),ball((.03,.045,.045),E,(g*.545,2.08,.1),seg=10,em=.9,pt=2)]
        for j in range(2):o.append(tube([(g*.51,2.13-.05*j,.05),(g*.6,2.24-.08*j,-.12),(g*.66,2.36-.12*j,-.3)],[.02,.034,.003],'#9ffff0',seg=6,k=3,flat=.3,em=.7,pt=2))
    F_('kc4',o)
def leher():
    for s,a,b in(('m','#b8243a','#f0596b'),('f','#ffd257','#ffd257')):
        o=[tube([(.17*K(q),1.585-.025*S(q),.03+.165*S(q)) for q in np.linspace(0,2*PI,25)],.056 if s=='m' else .045,lambda P:mx(a,b,ss(1.53,1.64,P[:,1])),seg=10,k=1,round_=False,pt=16)]
        if s=='m':
            o.append(ball((.05,.045,.04),'#d8344c',(.07,1.55,.2),seg=10,pt=14))
            for q in(-.02,.1):o.append(tube([(.07,1.54,.21),(.08+q*.6,1.44,.262),(.075+q,1.33,.285)],[.03,.045,.05],'#d8344c',seg=8,flat=.35,pt=14))
        F_('lh0'+s,o)
    def loop(d=.27,z=.325):return [(.17*S(q)*(1+.18*(1+K(q))/2),1.6-d*((1+K(q))/2)**1.7,-.06+(z+.06)*((1+K(q))/2)**.75+(-.09)*(1-(1+K(q))/2)) for q in np.linspace(-PI,PI,41)]
    L=loop(.25);o=[tube(L,.008,'#c9935a',seg=5,k=1,round_=False,pt=14)]
    for i in range(13,28):x,y,z=L[i];o.append(ball(.021,['#fff6ea','#8fe0ea','#ffb6a0'][i%3],(x,y,z+.006),seg=8,pt=14))
    x,y,z=L[20];o.append(surf([[(x+.075*u*S(a),y-.095*u*(.35+.65*K(a)*.9)-.01,z+.02+.02*S(u*PI*.8)+(.006 if i%2 else 0)*u) for i,a in enumerate(np.linspace(-1.25,1.25,13))] for u in(.06,.4,.75,1)],lambda P:mx('#ffd9c2','#ff9a80',ss(1.25,1.36,P[:,1])),closed=False,mods=[('SOLIDIFY',dict(thickness=.014,offset=0))],pt=14));F_('lh1',o)
    L=loop(.27);o=[tube(L,.024,lambda P:mx('#c93440','#ffffff',(np.abs(((P[:,1]*14+P[:,0]*6)%1)-.5)<.2)*1.),seg=7,k=1,flat=.4,round_=False,pt=14)];x,y,z=L[20];q=lathe([(0,-.014),(.082,-.014),(.088,0),(.074,.014),(.062,.008),(0,.008)],lambda P:mx('#e0951a','#ffe38a',ss(-.08,.08,P[:,0]+P[:,2])),seg=26,k=2,pt=14);tf(q,(x,y-.085,z+.012),(PI/2,0,0));o.append(q);o.append(mk([((.045 if i%2==0 else .02)*S(i*PI/5)+x,y-.085+(.045 if i%2==0 else .02)*K(i*PI/5),z+.024) for i in range(10)]+[(x,y-.085,z+.034)],[(i,(i+1)%10,10) for i in range(10)],'#fff2c0',closed=False,pt=14));F_('lh2',o)
    L=loop(.25);o=[tube(L,.013,'#3a2430',seg=6,k=1,round_=False,pt=14)]
    for i,h in((13,.07),(15,.09),(17,.115),(23,.115),(25,.09),(27,.07)):x,y,z=L[i];o+=[tube([(x,y,z+.008),(x*1.05,y-h*.55,z+.026),(x*.98,y-h,z+.022)],[.022,.017,.002],lambda P:mx('#e8d2a8','#fffaf0',ss(1.2,1.4,P[:,1])),seg=7,pt=14),ball(.02,'#ffc93d',(x,y,z+.01),seg=7,pt=14)]
    x,y,z=L[20];o+=[ball((.05,.066,.032),'#ff4a5a',(x,y-.055,z+.02),seg=12,em=.5,pt=14),rng((x,y-.055,z+.018),.06,17,'#ffc93d',.013,(PI/2,0,0),14)];F_('lh3',o)
    E='#4dffe0';c=(0,1.38,.42);o=[ball(.075,lambda P:mx('#3f58d8','#eafffb',np.clip(.5+.5*S_(np.arctan2(P[:,1],P[:,0])*2+np.hypot(P[:,0],P[:,1])*60),0,1)),c,seg=22,em=.8,pt=14),tube([(.175*S(q),1.59-.03*K(q),.02+.18*K(q)) for q in np.linspace(0,2*PI,29)],.022,'#ffd257',seg=7,k=1,round_=False,pt=16)]
    for r,a,b,cc in((.115,.5,.2,E),(.14,1.35,-.4,'#ff9ae0'),(.165,-.5,.6,'#ffd257')):o.append(rng(c,r,31,cc,.007,(a,0,b),14,em=.9,seg=6))
    for i in range(6):a=i*PI/3;o.append(ball(.012,'#ffffff',(c[0]+.17*K(a),c[1]+.17*S(a),c[2]+.03*S(a*2)),seg=6,em=1,pt=14))
    for g in(-1,1):o.append(tube([(g*.1,1.57,.19),(g*.09,1.49,.29),(g*.045,1.43,.37)],[.01,.014,.004],E,seg=6,em=.8,pt=14))
    F_('lh4',o)
def pentas():
    # panggung kecil buat ruang ganti
    w=lambda P:mx('#8a5a34','#d9a566',np.clip(.5+.3*S_(P[:,0]*21)+.35*nz(P*np.array([1,1,.25]),7),0,1));o=[lathe([(0,-.22),(1.5,-.22),(1.56,-.18),(1.56,-.04),(1.52,0),(0,0)],w,seg=56,k=1),rng((0,-.11,0),1.58,57,'#f3ddb4',.035,pt=0),rng((0,.004,0),1.32,57,'#fff3d6',.012,pt=0)]
    P=co(o[0]);i=0
    for x in np.linspace(-1.3,1.3,9):
        l=math.sqrt(1.5**2-x*x)*.985;o.append(tube([(x,.0,-l),(x,.0,l)],.006,'#5a3820',seg=4,k=1))
    for a in(.75,PI-.75,PI+.75,-.75):x,z=1.42*K(a),1.42*S(a);o+=[ball((.05,.05,.05),'#ffe9a8',(x,.06,z),seg=10,em=.9),lathe([(0,0),(.07,0),(.055,.03),(0,.03)],'#6b4a2a',seg=12,k=1,loc=(x,0,z))]
    fin('pentas',o,ao=.5,dist=.6)
if __name__=='__main__':
    reset();badan() if set(sys.argv[2].split(','))&{'badan','muka'} else None
    for f in sys.argv[2].split(','):
        if f!='badan':globals()[f]()
    done('k_'+sys.argv[1])
