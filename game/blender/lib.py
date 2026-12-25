# Alat pahat: membuat bentuk halus di Blender, memanggang AO, lalu menyimpan mesh ringkas untuk game. Sumbu game: Y ke atas.
import bpy,bmesh,math,random,os,pickle,numpy as np
from mathutils import Vector,Matrix,Euler,noise
OUT=os.environ.get('OUT','/tmp/claude-0/s/133060213620/scratchpad/out');PI=math.pi;S=math.sin;K=math.cos;S_=np.sin;K_=np.cos
def hx(c):
    if isinstance(c,str):return np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
    return np.array(c,float)
def mx(a,b,t):
    a,b=hx(a),hx(b);t=np.asarray(t,float)
    return a+(b-a)*(t[...,None] if t.ndim else t)
def mx_(a,b,t):return a+(np.asarray(b)-a)*np.asarray(t)[:,None]
def lt(c,k):return mx(c,'#ffffff',k) if k>0 else mx(c,'#0a0f24',-k)
def ss(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def nz(P,f=1,o=0):return np.array([noise.noise(Vector((p[0]*f+o,p[1]*f,p[2]*f-o))) for p in P])
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=64;s.render.bake.target='VERTEX_COLORS'
    s.world=bpy.data.worlds.new('w');return bpy.data.materials.new('m')
def act(o):
    for x in bpy.context.selected_objects:x.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o
def co(o):
    a=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',a);return a.reshape(-1,3)
def setco(o,P):o.data.vertices.foreach_set('co',np.asarray(P,np.float32).ravel());o.data.update()
def paint(o,col,sway=0,em=0,pt=0):
    me=o.data;n=len(me.vertices);P=co(o)
    v=lambda q:np.broadcast_to(np.asarray(q(P) if callable(q) else q,float),(n,)).copy()
    c=col(P) if callable(col) else np.tile(hx(col),(n,1))
    for nm,ty,d in[('col','FLOAT_COLOR',np.c_[c,np.ones(n)]),('sw','FLOAT',v(sway)),('em','FLOAT',v(em)),('pt','FLOAT',v(pt))]:
        a=me.attributes.get(nm) or me.attributes.new(nm,ty,'POINT');a.data.foreach_set('color' if nm=='col' else 'value',np.asarray(d,np.float32).ravel())
    return o
def tf(o,loc=(0,0,0),rot=(0,0,0),sc=1):
    s=Vector((sc,sc,sc) if np.isscalar(sc) else sc);o.data.transform(Matrix.LocRotScale(Vector(loc),Euler(rot),s))
    if s[0]*s[1]*s[2]<0:o.data.flip_normals()
    return o
def mod(o,t,**q):
    act(o);m=o.modifiers.new('x',t)
    for a,b in q.items():setattr(m,a,b)
    bpy.ops.object.modifier_apply(modifier=m.name)
def outward(o):
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def mk(V,F,col='#ffffff',loc=(0,0,0),rot=(0,0,0),sc=1,mods=(),closed=True,**k):
    me=bpy.data.meshes.new('p');me.from_pydata([tuple(map(float,v)) for v in V],[],F)
    o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o)
    if closed:outward(o)
    for t,q in mods:mod(o,t,**q)
    paint(o,col,**k);tf(o,loc,rot,sc);return o
def dup(o,loc=(0,0,0),rot=(0,0,0),sc=1):
    n=o.copy();n.data=o.data.copy();bpy.context.collection.objects.link(n);return tf(n,loc,rot,sc)
def surf(G,col,cu=False,cv=False,cap=False,**k):
    n,m=len(G),len(G[0]);F=[]
    for i in range(n-(not cu)):
        for j in range(m-(not cv)):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m))
    if cap:F+=[tuple(range(m)),tuple((n-1)*m+j for j in range(m))]
    k.setdefault('closed',cap or(cu and cv));return mk([p for r in G for p in r],F,col,**k)
def ball(r,col,loc=(0,0,0),rot=(0,0,0),seg=14,**k):
    r=(r,r,r) if np.isscalar(r) else r;m=max(5,int(seg*.62));V=[(0,r[1],0)];F=[]
    for i in range(1,m):
        a=PI*i/m
        for j in range(seg):b=2*PI*j/seg;V.append((r[0]*S(a)*K(b),r[1]*K(a),r[2]*S(a)*S(b)))
    V.append((0,-r[1],0));e=len(V)-1
    for j in range(seg):
        F.append((0,1+j,1+(j+1)%seg));F.append((e,e-seg+(j+1)%seg,e-seg+j))
        for i in range(m-2):a=1+i*seg;F.append((a+j,a+seg+j,a+seg+(j+1)%seg,a+(j+1)%seg))
    return mk(V,F,col,loc,rot,**k)
def cat(P,k=4):
    P=np.asarray(P,float)
    if len(P)<3 or k<2:return P
    Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(k):t=j/k;o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(P[-1]);return np.array(o)
def tube(pts,rad,col,seg=8,k=3,flat=1,round_=True,up=None,**kw):
    pts=np.asarray(pts,float);rad=np.full(len(pts),rad,float) if np.isscalar(rad) else np.asarray(rad,float)
    A=cat(np.c_[pts,rad],k);P,R=A[:,:3],np.maximum(A[:,3],.0015);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    n=np.cross(T[0],up if up is not None else([0,0,1] if abs(T[0][2])<.8 else [1,0,0]));n/=np.linalg.norm(n);G=[]
    def ring(p,t,n,r):b=np.cross(t,n);return[p+r*(K(q)*n*flat+S(q)*b) for q in np.linspace(0,2*PI,seg,endpoint=False)]
    for i in range(len(P)):
        n=n-T[i]*(n@T[i]);n/=np.linalg.norm(n)+1e-9
        if i==0 and round_:G+=[ring(P[0]-T[0]*R[0]*S(q),T[0],n,R[0]*K(q)) for q in(1.35,.75)]
        G.append(ring(P[i],T[i],n,R[i]))
        if i==len(P)-1 and round_:G+=[ring(P[i]+T[i]*R[i]*S(q),T[i],n,R[i]*K(q)) for q in(.75,1.35)]
    return surf(G,col,cv=True,cap=True,**kw)
def lathe(prof,col,seg=20,k=3,sx=1,sz=1,close=True,**kw):
    A=cat(prof,k);G=[[(max(r,.002)*K(q)*sx,y,max(r,.002)*S(q)*sz) for q in np.linspace(0,2*PI,seg,endpoint=False)] for r,y in A];return surf(G,col,cv=True,cap=close,**kw)
def box(w,h,d,col,loc=(0,0,0),rot=(0,0,0),b=.04,n=2,**kw):
    V=[(x*w/2,y*h/2,z*d/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    return mk(V,F,col,loc,rot,mods=[('BEVEL',dict(width=min(b,min(w,h,d)*.48),segments=n,limit_method='NONE'))] if b else [],**kw)
def join(L):
    L=[o for o in L if o]
    if len(L)==1:return L[0]
    for x in bpy.context.selected_objects:x.select_set(False)
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();return L[0]
def attr(me,n,w=1):
    a=np.empty(len(me.vertices)*w,np.float32);me.attributes[n].data.foreach_get('color' if w==4 else 'value',a);return a.reshape(-1,w) if w>1 else a
def fuse(L,vox=.04,sm=4,tgt=None,blend=.05,**k):
    # leburkan beberapa bentuk jadi satu kulit halus; warna diambil dari bentuk asal terdekat
    src=join(L);P=co(src);c=attr(src.data,'col',4)[:,:3];mod(src,'REMESH',mode='VOXEL',voxel_size=vox);mod(src,'SMOOTH',factor=.5,iterations=sm)
    if tgt and len(src.data.vertices)>tgt:mod(src,'DECIMATE',ratio=tgt/len(src.data.vertices))
    Q=co(src);C=np.empty((len(Q),3))
    for i in range(0,len(Q),400):
        d=((Q[i:i+400,None]-P[None])**2).sum(2);w=np.exp(-(d-d.min(1,keepdims=True))/(blend*blend));w/=w.sum(1,keepdims=True);C[i:i+400]=w@c
    return paint(src,lambda _:C,**k)
def fan(base,tip,col,edge=None,n=14,m=5,wave=.02,sc=.06,nrm=(0,0,1),em=0,sway=0,pt=0):
    # sirip: dari garis pangkal ke garis ujung, ada tulang sirip dan tepi bergerigi halus
    re=lambda Q:np.array([np.interp(np.linspace(0,1,n),np.linspace(0,1,len(Q)),Q[:,i]) for i in range(3)]).T
    A,B=re(cat(base,8)),re(cat(tip,8));N=np.array(nrm,float);G=[];C=[];e=hx(edge) if edge is not None else lt(col,.25)
    for i in range(n):
        r=[]
        for j in range(m+1):
            t=j/m;q=1-sc*(i%2)*t*t;r.append(A[i]+(B[i]-A[i])*t*q+N*(wave*(1 if i%2 else -1)*S(min(1,t*1.2)*PI*.8)+wave*1.5*S(i*.9)*t*t));C.append(mx(lt(col,-.22+.12*(i%2)),e,ss(.15,1,t)))
        G.append(r)
    return surf(G,lambda P:np.array(C),em=em,sway=sway,pt=pt)
DB={};LOD={**{f'palm{i}':.4 for i in range(3)},**{f'bush{i}':.3 for i in range(4)},'bamboo':.4,'tree0':.35,'tree1':.4,'tree3':.35,'payung':.3,'dead':.35,'mush':.3,**{f'tebing{i}':.35 for i in range(4)},**{f'rock{i}':.35 for i in range(4)}}
def fin(name,L,ao=.62,dist=.7,ground=None,sharp=48,rig=None,tint='#1a1440'):
    o=join(L);me=o.data;o.name=name;M=bpy.data.materials['m'];me.materials.clear();me.materials.append(M)
    for p in me.polygons:p.use_smooth=True
    g=None
    if ground is not None:g=mk([(-30,ground,-30),(30,ground,-30),(30,ground,30),(-30,ground,30)],[(0,3,2,1)],closed=False)
    if ao:
        a=me.color_attributes.new('AO','FLOAT_COLOR','POINT');me.color_attributes.active_color=a;bpy.context.scene.world.light_settings.distance=dist;act(o);bpy.ops.object.bake(type='AO');A=attr(me,'AO',4)[:,0].astype(float);E=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',E);E=E.reshape(-1,2);dg=np.bincount(E.ravel(),minlength=len(A))+1e-9
        for _ in range(4):A=.4*A+.6*(np.bincount(E[:,0],A[E[:,1]],len(A))+np.bincount(E[:,1],A[E[:,0]],len(A)))/dg
    else:A=np.ones(len(me.vertices))
    if g:bpy.data.objects.remove(g)
    me.set_sharp_from_angle(angle=math.radians(sharp));mod(o,'WEIGHTED_NORMAL',keep_sharp=True)
    me.calc_loop_triangles();T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',T);vi=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',vi);N=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)
    P=co(o);c=attr(me,'col',4)[:,:3];k=(1-ao)+ao*np.clip(A*1.12,0,1);em=attr(me,'em');k=np.maximum(k,np.clip(em*1.5,0,1));c=np.clip(c*k[:,None]+hx(tint)*(1-k[:,None])*.22,0,1)
    v=vi[T];cols=[P[v],np.round(N[T]*42)/42,c[v],attr(me,'sw')[v][:,None],em[v][:,None]]
    if rig is not None:J,W=rig(P,attr(me,'pt'));cols+=[J[v],W[v]]
    X=np.hstack(cols).astype(np.float32);_,ix,inv=np.unique(np.round(X*2000).astype(np.int64),axis=0,return_index=True,return_inverse=True);X=X[ix];F=inv.ravel().reshape(-1,3)
    F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];u,first=np.unique(F.ravel(),return_index=True);od=u[np.argsort(first)];rm=np.empty(len(X),np.int64);rm[od]=np.arange(len(od))
    DB[name]=(X[od],rm[F].astype(np.uint32));n=len(DB)-1;print(name,len(od),len(F),flush=True)
    if name in LOD:   # versi hemat untuk dilihat dari jauh
        q=o.copy();q.data=o.data.copy();bpy.context.collection.objects.link(q);o.matrix_world=Matrix.Translation((500,0,0));mod(q,'DECIMATE',ratio=LOD[name]);fin(name+'_l',[q],ao,dist,ground,sharp,None,tint)
    o.matrix_world=Matrix.Translation((n%8*6,-(n//8)*6,0))@Matrix.Rotation(PI/2,4,'X');return o
def done(tag):
    os.makedirs(OUT,exist_ok=True)
    with open(f'{OUT}/{tag}.pkl','wb') as f:pickle.dump(DB,f)
    m=bpy.data.materials['m'];m.use_nodes=True;nt=m.node_tree;a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='col';nt.links.new(a.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{tag}.blend',compress=True)
# ---- bentuk yang dipakai berulang
def paintadd(o,b):
    a=attr(o.data,'sw')*.8+b;o.data.attributes['sw'].data.foreach_set('value',a.astype(np.float32))
def frond(L,W,col,droop=1,n=9,sway=1,loc=(0,0,0),rot=(0,0,0),curl=.0,rise=.35):
    # daun kelapa: tulang melengkung dengan helai di kiri dan kanan
    sp=lambda t:np.array([L*(t-.12*droop*t**3),L*(rise*t-(.55+.25*droop)*t*t),curl*L*t*t]);f=lambda P:np.clip(np.linalg.norm(P,axis=1)/L,0,1)**1.5*sway
    o=[tube([sp(t) for t in np.linspace(0,1,7)],np.linspace(.05,.012,7),lt(col,.18),seg=5,k=2,sway=f)];V=[];F=[];C=[]
    for i in range(n*2):
        t=.1+.88*(i//2)/(n-1);s=1 if i%2 else -1;p=sp(t);d=sp(min(1,t+.03))-sp(t-.03);d/=np.linalg.norm(d);l=W*(max(0,S(min(1,t*1.15+.12)*PI))**.6*.85+.12);dr=d*.62+np.array([0,-.22,s*.8]);w=d*(L/n*.42);b=len(V)
        for q,(ww,y) in enumerate([(.55,0),(1,.05),(.75,.0),(.06,-.16)]):
            c=p+dr*l*q/3+np.array([0,y*l*2-.10*l*(q/3)**2,0]);V+=[c-w*ww,c+w*ww];k=lt(col,-.16+.12*q+.06*(i%3));C+=[lt(k,-.12),k]
        for q in range(3):F.append((b+q*2,b+q*2+1,b+q*2+3,b+q*2+2))
    o.append(mk(V,F,lambda P:np.array(C),closed=False,sway=f));return tf(join(o),loc,rot)
def palm(H=4.6,bend=.9,seed=1,cols=('#3aa655','#58c765'),nf=11,coco=True):
    r=random.Random(seed);P=[(bend*t**1.8,H*t,0.18*S(t*3)) for t in np.linspace(0,1,9)];tr=[.33,.24,.2,.185,.175,.165,.155,.15,.17]
    bark=lambda p:mx('#7d5532','#b98a5a',np.clip(.5+.42*S_(p[:,1]*17)+.2*nz(p,3),0,1))
    A=cat(P,6);R=np.interp(np.linspace(0,1,len(A)),np.linspace(0,1,9),tr);R=R*(1+.055*np.array([1 if i%2 else -1 for i in range(len(R))]))
    o=[tube(A,R,bark,seg=12,k=1,sway=lambda p:.35*np.clip(p[:,1]/H,0,1)**2)];x,y,z=P[-1]
    for i in range(nf):
        a=i*2*PI/nf+r.random()*.3;l=i%2;q=frond(2.05+r.random()*.4,.78,lt(cols[l],r.random()*.12-.06),droop=.9+.5*l,loc=(x,y+.05,z),rot=(0,a,0),curl=r.random()*.2-.1,rise=.22 if l else .62);paintadd(q,.35);o.append(q)
    if coco:
        for i in range(4):o.append(ball((.19,.22,.19),lambda p:mx('#5a3820','#8a5c34',ss(-.2,.25,p[:,1])),(x+K(i*1.6)*.25,y-.17,z+S(i*1.6)*.25),seg=10,sway=.36))
    return o
def rock(r,col,seed=0,sq=(1,.75,1),loc=(0,0,0),moss=None,seg=20):
    o=ball(r,'#ffffff',seg=seg);P=co(o);n=P/np.linalg.norm(P,axis=1)[:,None];d=nz(n,1.3,seed*7.1)*.38+nz(n,3.1,seed*3.3)*.13;Q=n*r*(1+d)[:,None];Q=np.where(Q>.72*r,.72*r+(Q-.72*r)*.35,Q)*np.array(sq);setco(o,Q)
    def c(p):
        k=mx(lt(col,-.28),lt(col,.2),np.clip(ss(-.7*r,.8*r,p[:,1])+.35*nz(p,2.6/r,seed),0,1));return mx_(k,hx(moss),ss(.25,.6,p[:,1]/r+.5*nz(p,2/r,seed+4))) if moss else k
    return tf(paint(o,c),loc)
def crown(r,col='#ffcf3a',gem='#ff5a6a',loc=(0,0,0),rot=(0,0,0),n=5):
    G=[]
    for j,(h,k) in enumerate([(-.5,1),(-.42,1.07),(-.2,1.03),(.1,1.05),(.32,1.09)]):
        up=lambda q:1.02*(.5+.5*K(q*n))**1.6 if j==4 else .32*(.5+.5*K(q*n)) if j==3 else 0
        G.append([(r*k*K(q),r*(h+up(q)),r*k*S(q)) for q in np.linspace(0,2*PI,n*8,endpoint=False)])
    o=[surf(G,lambda P:mx(lt(col,-.18),lt(col,.35),ss(-.5*r,1.1*r,P[:,1])),cv=True,mods=[('SOLIDIFY',dict(thickness=r*.13,offset=-1))])]
    o.append(tube([(r*1.04*K(q),-.44*r,r*1.04*S(q)) for q in np.linspace(0,2*PI,25)],r*.09,lt(col,.2),seg=6,k=1,round_=False))
    for i in range(n):a=i*2*PI/n;o+=[ball(r*.15,lt(col,.4),(r*1.1*K(a),r*1.42,r*1.1*S(a)),seg=8),ball((r*.13,r*.16,r*.13),gem,(r*1.03*K(a),-.1*r,r*1.03*S(a)),seg=8,em=.25)]
    return tf(join(o),loc,rot)
def eye(r,loc,d,iris='#2a1b10',seg=24,sq=1,pt=0):
    # bola mata: iris, pupil, dan pantulan cahaya
    d=np.array(d,float);d/=np.linalg.norm(d)
    def c(P):
        k=(P/(np.linalg.norm(P,axis=1)[:,None]+1e-9))@d;w=np.tile(hx('#ffffff'),(len(P),1));w=mx_(w,lt(iris,.12),ss(.7,.76,k));return mx_(w,hx('#0b0d18'),ss(.8,.86,k))
    o=ball(r,c,seg=seg);tf(o,loc,sc=1);u=np.array([0,1,0])-d*d[1];u/=np.linalg.norm(u)+1e-9;s=np.cross(d,u);L=np.array(loc,float)
    return join([o,ball(r*.2,'#ffffff',L+(d*.93+u*.34+s*.18)*r,seg=8,em=1),ball(r*.1,'#ffffff',L+(d*.96-u*.26-s*.1)*r,seg=6,em=.8)])
