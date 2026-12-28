GD=[(0,.150),(25,.146),(45,.118),(62,.09),(72,.055),(82,.04),(95,.035),(115,.0),(135,-.03),(155,-.06),(180,-.065)]# kulit rambut disembunyiin di balik lembaran
# bentuk dua rambut di rambut2.py. Satuan: jari-jari kepala .165, y dari mata
# poni belah tengah: jatuh miring dari belahan ke pelipis, lewat ujung mata, lalu menipis jadi helai halus sebatas dagu
def poniTirai(s,sg):
    e=s.ey;r=lambda P:(P-s.C)*[1,.12,1]
    # el akar di belahan, (arah,tinggi sudut) yang dilewati, arah waktu menggantung, tinggi ujung, lebar, mulai lancip, tebal, lekuk ujung, angkat
    for i,(el,A,g,y,w,a_,tb,xi,l) in enumerate([
        (74,((13,63),(33,46),(52,24)),62,-.130,.070,.34,.022,.016,.036),
        (66,((12,57),(30,41),(47,20)),57,-.148,.066,.32,.020,.024,.041),
        (58,((10,51),(26,37),(42,17)),52,-.118,.056,.30,.017,.022,.043),
        (47,((7,42.5),(20,33),(37,15)),48,-.088,.046,.26,.013,.012,.040),
        (62,((13,54),(32,38),(50,18)),60,-.168,.024,.30,.011,.034,.050),
        (55,((9,48),(24,35),(40,15)),50,-.140,.017,.30,.009,.024,.052),
        (50,((7,43),(19,31),(34,14)),44,-.066,.012,.30,.007,.006,.047)]):
        K=[s.pt(sg*1.5,el,l*.35)]+[s.pt(sg*p,q,l*(.75+.12*j)) for j,(p,q) in enumerate(A)];q=K[-1]-s.C;rr=np.hypot(q[0],q[2]);u=rad(g);X=lambda R,y,dx=0.:np.array([sg*(np.sin(u)*R-dx),e+y,.075+np.cos(u)*R])
        K+=[X(rr*1.01,-.035),X(rr*.985,y*.45-.01),X(rr*.94,y*.78,xi*.25),X(rr*.92,y,xi)]
        s.gulung(K,lancip(w,a_,.55,.9) if w>.03 else lancip(w,.45,.6),lambda t,tb=tb:tb*(1-.75*max(0,(t-.4)/.6)),r,n=28 if w>.03 else 22,m=8 if w>.03 else 4,ay=.065,alur=.05 if w>.03 else 0,na=6,fase=i,kol=i%2,ph=2.4)
def kuncirOmbak(s):
    # belah tengah, helai memusat ke ikatan di samping, poni tirai, dua kuncir ombak panjang
    s.kulit(GD);e=s.ey;IK=(110,-6)
    awal=lambda q:s.D(0,41+q*181)
    turun=lambda q,t:np.array([.10*(1-ss(0,.3,q)),-.52*(1-ss(0,.34,q))-.20*ss(.80,1,q),.30*(1-ss(0,.3,q))])*np.sin(np.pi*t)
    for sg in(1,-1):
        s.tudung(awal,IK,turun,lambda q,t:(.030+.006*np.sin(np.pi*t))*(.30+.70*ss(0,.10,q))-.012*ss(.8,1,t)*ss(0,.1,q),sg)
        X=lambda L:[np.array([x*sg,e+y,z]) for x,y,z in L]
        poniTirai(s,sg)
        # kuncir
        J=[(.150,-.012,.022),(.190,.006,.012),(.236,-.040,.004),(.246,-.105,.002),(.205,-.180,.0),(.198,-.235,.0),(.250,-.310,-.004),(.256,-.365,-.006),(.214,-.440,-.008),(.216,-.485,-.008),(.258,-.545,-.006)]
        K=X(J);LB=.112;lb=lambda t:float(np.interp(t,[0,.06,.16,.8,1],[.45,.62,1,1,.8]))
        for g,w,t1,kl,dz,kol in((-.33,.44,.93,-.052,.0,0),(0,.52,1.,-.012,.006,1),(.33,.44,.96,.034,.0,0),(-.17,.42,.90,-.030,-.020,1),(.17,.42,.95,.012,-.020,0)):
            K2=[k+[0,0,dz] for k in K];s.gulung(K2,lambda t,w=w:LB*w*lb(t)*max(0,1-max(0,(t-.70)/.30)**1.5)**.85,lambda t:.050*lb(t)*(1-.75*max(0,(t-.72)/.28)),[0,0,1],datar=[1,0,0],n=46,m=8,geser=lambda t,g=g,kl=kl:-sg*(LB*g*lb(t)-kl*float(ss(.62,1,t))**1.6),t1=t1,alur=.05,na=5,kol=kol,fase=g*7,ph=1/.7,g=1)
        # helai lepas di pinggir, sejajar kuncirnya
        def lepas(t0,t1,sd,lari,w=.0075,jr=.013):
            s.gulung(K,lambda t:w*(.35+.65*float(ss(0,.12,t)))*max(0,1-max(0,(t-.7)/.3)**1.4),lambda t:.008*(1-.8*t*t),[0,0,1],datar=[1,0,0],n=int(8+48*(t1-t0)),m=4,t0=t0,t1=t1,geser=lambda t:-sg*sd*(LB*.5*lb(t0+(t1-t0)*t)+jr*float(ss(0,.14,t))-.010*(1-float(ss(0,.14,t)))+lari*float(ss(.72,1,t))**1.6),alur=0,ph=1/.7,g=1)
        lepas(.03,.52,1,.062);lepas(.40,.80,1,-.004,.007);lepas(.70,1.,1,.030,.007);lepas(.22,.72,-1,.004);lepas(.60,.99,-1,.026,.007)
        # simpul: rambutnya sendiri yang ngelilingin
        T=K[0]*.62+K[1]*.38;ax=nm(K[1]-K[0]);u=nm(np.cross(ax,[0,1,.2]));v=np.cross(ax,u);cincin(s,T,ax,.030,.010,None)
def cincin(s,c,ax,r,h,C,ay=0.,k=1.,pipih=1.,kaku=False,g=0):
    ax=nm(np.array(ax,float));u=nm(np.cross(ax,[0,.2,1.]));v=np.cross(ax,u);m=16;a=np.linspace(0,PI2,m+1);b=np.linspace(0,PI2,8);R=np.cos(a)[:,None]*u*1.+np.sin(a)[:,None]*v*pipih
    G=c+R[None]*(r+h*np.cos(b))[:,None,None]+ax*(h*1.25*np.sin(b))[:,None,None];L=R[None]*np.cos(b)[:,None,None]+ax*np.sin(b)[:,None,None];U=np.stack([np.broadcast_to((.14+.72*np.abs(a/np.pi-1))/5,(8,m+1)),np.repeat(np.linspace(.1,.2,8)[:,None],m+1,1)],-1)
    s.kisi(G,L,U,k,ay,C=C,kaku=kaku,g=g)
def kepangPita(s):
    # belah tengah, semua disisir ke belakang bawah, kepang tebal satu, pita merah bersalju
    s.kulit(GD);e=s.ey;IK=(180,-31)
    HL=[(0,41),(20,38),(38,31),(52,22),(62,8),(70,-8)]# garis rambut depan
    def awal(q):
        if q<.38:return s.D(0,118-(118-41)*q/.38)
        x=(q-.38)/.62*5;i=min(4,int(x));f=x-i;return s.D(*(np.array(HL[i])*(1-f)+np.array(HL[i+1])*f))
    turun=lambda q,t:np.array([.55*ss(.0,.35,q)*(1-.3*ss(.6,1,q)),-.10*ss(.3,.6,q)-.62*ss(.55,1,q),.10*ss(.4,.9,q)])*np.sin(np.pi*t)
    for sg in(1,-1):
        s.tudung(awal,IK,turun,lambda q,t:(.028+.018*np.sin(np.pi*t))*(.30+.70*ss(1,.90,q))+.022*ss(.45,.8,t)*ss(.5,1,q)-.010*ss(.88,1,t),sg,n=56,m=26,klp=11)
        poniTirai(s,sg)
    # kepang: ruas bertumpuk, tiap ruas mekar ke bawah dan tepinya melengkung
    bz=lambda y:-.098-.030*np.sin(np.pi*np.clip((-.06-y)/.40,0,1));Kp=[np.array([0,e+y,bz(y)]) for y in(-.050,-.12,-.20,-.28,-.36,-.425)]
    n,m=62,20;P=spl(Kp,n);T=nm(np.gradient(P,axis=0));a=np.linspace(0,PI2,m+1);S_=np.array([1.,0,0]);G=np.zeros((n,m+1,3));K=np.zeros((n,m+1));t=np.linspace(0,1,n);RU=6
    for i in range(n):
        O=nm(np.cross(S_,T[i]));O=O if O[2]<0 else -O;x,z=np.cos(a),np.sin(a);f=t[i]*RU+.34*np.abs(x)**1.6-.10;p=f%1;p=np.where(f<0,.5,p)
        b=.80+.20*np.sin(np.pi*np.clip(p*.86+.10,0,1))**.8;tutup=ss(1.,.93,t[i])*.55+.45;W=(.108+.012*np.sin(np.pi*t[i]))*ss(-.18,.12,t[i])*tutup
        G[i]=P[i]+(S_*(x*W/2)[:,None]+O*(z*W*.40)[:,None])*b[:,None];K[i]=.70+.33*ss(.0,.34,p)*ss(1.06,.78,p)
    U=np.stack([np.broadcast_to((.14+.72*np.abs((a/PI2*4)%2-1))/5,(n,m+1)),np.repeat((.04+.36*np.abs((t*3)%2-1))[:,None],m+1,1)],-1)
    s.kisi(G,G-P[:,None],U,K,lentur(t*.76)[:,None],tutup=True,g=1,irit=(range(0,n,2),[0,2,5,7,10,12,15,17]))
    B=P[-1];cincin(s,B+[0,-.004,0],[0,1,.12],.023,.0085,MERAH,ay=lentur(.76),pipih=.85,g=1)
    for x,w,dx,dy,z,kol in((-.012,.040,-.030,-.105,-.004,0),(.0,.052,-.022,-.128,.002,1),(.014,.036,-.004,-.098,-.004,0),(.004,.030,.016,-.085,.006,1)):
        s.gulung([B+[x*.4,.002,z*.3],B+[x*1.5,-.030,z],B+[x*1.6,-.062,z],B+[x+dx,dy,z*1.5]],lancip(w,.35,.6),lambda t,w=w:w*.62*(1-.75*max(0,(t-.4)/.6)),[0,0,-1],n=16,m=8,ay0=lentur(.76),alur=.05,na=5,kol=kol,ph=1.,g=1)
    pita(s,np.array([0,e-.062,-.142]))
# pita: dua lipatan berongga (lebarnya tegak), simpul, dua juntai, salju timbul tipis
def pita(s,c,Z=.80):
    lx=lambda x:-.034*(1-(1-x)**2)# makin ke luar makin ngikutin kepala
    # f lipatan dari simpul ke luar, f juntai dari simpul ke bawah: salju ikut persis kainnya
    fl=lambda P:lentur(np.clip((np.abs(np.asarray(P)[...,0]-c[0])/Z-.022)/.222,0,1)**1.15)
    for sg in(1,-1):
        n,m=30,13;u=np.linspace(0,1,n);G=np.zeros((n,m,3));K=np.zeros((n,m));L=np.zeros((n,m,3));Px=lambda p,y:None
        def titik(p,v):# p 0-1 muka belakang ke luar, 1-2 balik lewat dalam; v -1..1 tegak
            x=p if p<1 else 2-p;xe=np.sin(min(x,1)*np.pi/2)**.9 if x>.0 else 0;hx=.030+.066*ss(0,.85,x)+.006*np.sin(np.pi*x);X=.016+.232*xe;Y=v*hx-.075*xe**1.4*1.0+.012*np.sin(np.pi*x)-.010*v*0
            tb=.030*np.sin(np.pi*min(1,x*.93+.04))**.7;z=(-tb if p<1 else tb*.75)-.004;lp=.0055*np.cos(v*7.2)*(1-ss(.15,.85,x))*ss(0,.06,x)*(1 if p<1 else -1)
            return c+Z*np.array([sg*X,Y,z-lp+.050*xe**2]),1-.34*(1-ss(.1,.75,x))*(.5-.5*np.cos(v*7.2))
        for i,q in enumerate(u):
            for j,v in enumerate(np.linspace(-1,1,m)):
                p=2*q;G[i,j],K[i,j]=titik(p,v);K[i,j]*=1 if p<=1 else .62;L[i,j]=[sg*(1 if .85<p<1.15 else 0),0,-1 if p<=1 else 1]
        s.kisi(G,L,np.zeros((n,m,2)),K,fl(G),C=MERAH,kaku=True,g=2 if sg>0 else 3)
        def salju(x,v,r,putar=0.,besar=False,jt=None):
            f=jt or(lambda x,v:titik(x,v)[0]);o=f(x,v);dx=nm(f(x+.02,v)-f(x-.02,v));dy=f(x,v+.02)-f(x,v-.02);nn=nm(np.cross(dx,dy));nn=-nn if nn[2]>0 else nn;dy=nm(np.cross(nn,dx));dy=-dy if dy[1]<0 else dy
            def kep(pp,ww=1.):
                pp=np.array(pp,float);P=o+dx*pp[:,:1]*r*Z+dy*pp[:,1:]*r*Z+nn*.0022
                k=len(P);s.taruh(P,np.repeat(nn[None],k,0),[0,0],np.array([[0,i,i+1,i+1] for i in range(1,k-1)]) if k>3 else np.array([[0,1,2,2]]),1.,fl(P) if jt is None else lentur(np.full(k,x)),kaku=True,C=SALJU,g=(2 if sg>0 else 3)+(0 if jt is None else 2))
            rt=lambda P,a:[(x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a)) for x,y in P]
            if besar:
                for i in range(6):
                    a=i*np.pi/3+putar;kep(rt([(-.055,.24),(.055,.24),(.055,.92),(0,1.),(-.055,.92)],a));kep(rt([(0,.52),(.26,.74),(.20,.84),(0,.68)],a));kep(rt([(0,.52),(0,.68),(-.20,.84),(-.26,.74)],a));b=(i+1)*np.pi/3+putar;q=lambda R,a:(-R*np.sin(a),R*np.cos(a));kep([q(.20,a),q(.31,a),q(.31,b),q(.20,b)])
            else:
                for i in range(3):kep(rt([(-.17,-.2),(0,-1),(.17,-.2),(.17,.2),(0,1),(-.17,.2)],i*np.pi/3+putar))
        salju(.62,-.02,.036,.1,True);salju(.70,.66,.014,.2);salju(.45,.60,.009);salju(.74,-.66,.014);salju(.46,-.58,.010,.3);salju(.60,-.74,.006)
        # juntai: di bawah lipatan, ujungnya miring
        n,m=18,9;G=np.zeros((n,m,3));K=np.zeros((n,m))
        def juntai(t,v):
            hw=.017+.034*float(ss(0,.75,t));L=.275-.045*v;q=t*L;return c+Z*(np.array([sg*(.010+.46*q+.10*q*q*3),-.012-.88*q,.004+.030*np.sin(np.pi*t*.9)*0+.045*t-.006*np.cos(v*5)*(1-t)*1.])+np.array([sg*.88,.46*1.,0])*v*hw)
        for i,t in enumerate(np.linspace(0,1,n)):
            for j,v in enumerate(np.linspace(-1,1,m)):G[i,j]=juntai(t,v);K[i,j]=.92-.30*(1-t)**.8*(.5-.5*np.cos(v*5))
        s.kisi(G,np.broadcast_to([0,0,-1.],G.shape),np.zeros((n,m,2)),K,lentur(np.linspace(0,1,n))[:,None],C=MERAH,kaku=True,g=4 if sg>0 else 5)
        salju(.80,.05,.015,.2,jt=juntai);salju(.66,.30,.008,jt=juntai);salju(.67,-.36,.007,jt=juntai)
    # simpul
    a=np.linspace(0,PI2,17);y=np.linspace(-1,1,9);R=.027+.004*np.cos(y*1.5);G=np.stack([np.stack([np.cos(a)*r,np.full(17,v*.036),np.sin(a)*r*1.25-.012],-1) for r,v in zip(R*(1-.35*np.abs(y)**5),y)])*(Z+.06)+c
    s.kisi(G,G-c+[0,0,.012],np.zeros((9,17,2)),(.86+.14*np.cos(a*5))[None],0.,tutup=True,C=[v*.94 for v in MERAH],kaku=True)
