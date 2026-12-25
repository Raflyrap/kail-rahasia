import sys;sys.path.insert(0,'/home/user/mancing/blender')
import bpy
from world import *
import isles as I
FONT='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
# ===== tanah tiap pulau: tinggi dari denah bersama (isles.py) =====
def tanah():
    A=270;D=np.r_[-9,-6,-4,-2.6,-1.7,-1,-.5,-.15,.15,.45,.8,1.2,1.7,2.2,2.7,3.3,4.1]
    for i in range(4):
        a=np.linspace(0,2*PI,A,endpoint=False);R=I.Rad(i,a);n=np.sqrt(1+(I.dRad(i,a)/R)**2);rs=[np.where(D_<0,R-D_*np.minimum(n,1.5),R-D_*np.minimum(n,1.6)) for D_ in D];r0=rs[-1]
        for t in np.linspace(0,1,45)[1:]:rs.append(np.maximum(r0*(1-t),.02))
        G=[]
        for k in range(A):
            r=np.array([q[k] for q in rs]);x,z=r*K(a[k]),r*S(a[k]);G.append(list(zip(x,I.hgt(i,x,z),z)))
        o=surf(G,lambda P:mx('#d6d6d6','#ffffff',np.clip(.5+.9*nz(P,.35,i),0,1)),cu=True,closed=False);me=o.data
        if sum(p.normal.y*p.area for p in me.polygons)<0:me.flip_normals()
        fin(f'land{i}',[o],ao=0,sharp=180)
# ===== rumput: helai melengkung, dekat = rapat, jauh = hemat =====
def rumput():
    CL=[('#33561f','#6f9c3a','#b3c766'),('#22452a','#4c7f45','#94b070'),('#4a3524','#8a6a3f','#c9a868'),('#1f3f6a','#3f86a0','#8fe0d2')]
    for i,(c0,c1,c2) in enumerate(CL):
        for tag,nb,seg,wd,rad in(('a',17,(0,.34,.68,1),.017,.3),('b',7,(0,.5,1),.036,.3)):
            rg=random.Random(i*7+nb);V=[];F=[];C=[];W=[]
            for j in range(nb):
                q=j*2.39996+rg.random();r=rad*math.sqrt((j+.5)/nb);bx,bz=r*K(q),r*S(q);h=(.26+.34*rg.random()**1.3)*(.8 if i==2 else 1);b=rg.random()*2*PI;ln=h*(.25+.55*rg.random());dx,dz=K(b)*ln,S(b)*ln;f=b+PI/2+(rg.random()-.5)*1.2;w=wd*(.75+.5*rg.random());dry=rg.random()
                top=mx(c1,c2,.25+.75*dry) if dry>.45 else hx(c1);m=len(V)
                for s,t in enumerate(seg):
                    p=np.array([bx+dx*t*t,h*(t-.18*t*t*(ln/h)),bz+dz*t*t]);c=mx(c0,top,t**.8)
                    if s==len(seg)-1:V.append(p);C.append(c);W.append(t)
                    else:
                        o=np.array([K(f),0,S(f)])*w*(1-.55*t);V+=[p-o,p+o];C+=[c,c];W+=[t,t]
                for s in range(len(seg)-2):F.append((m+2*s,m+2*s+1,m+2*s+3,m+2*s+2))
                e=m+2*(len(seg)-2);F.append((e,e+1,e+2))
            fin(f'gr{i}{tag}',[mk(V,F,lambda P:np.array(C),closed=False,sway=lambda P:np.array(W)**1.6*.9)],ao=0,sharp=180)
# ===== huruf besar nama pulau =====
def teks(s,h,ext,bev,col,em=0):
    cu=bpy.data.curves.new('t','FONT');cu.body=s;cu.font=bpy.data.fonts.load(FONT);cu.align_x='CENTER';cu.size=h/.727;cu.extrude=ext;cu.bevel_depth=bev;cu.bevel_resolution=1;cu.resolution_u=4;cu.space_character=1.06
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);act(o);bpy.ops.object.convert(target='MESH');me=o.data;me.materials.clear();mod(o,'WELD',merge_threshold=.0004);return paint(o,col,em=em)
def huruf():
    W=['KELAPA','KABUT','KAWAH','BINTANG'];H=[1.55,1.6,1.65,1.5]
    for i,s in enumerate(W):
        h=H[i];y0=.42
        def col(P,i=i,h=h):
            t=np.clip((P[:,1])/h,0,1);side=P[:,2]<.1
            if i==0:k=mx('#ff7f5a','#fff4e2',ss(.05,.62,t));side_c='#d9563c'
            if i==1:k=mx_(mx('#6d7a6a','#dfe4d8',ss(0,.8,t)),hx('#6f9a55'),ss(.12,.5,nz(P,2.2,4))*ss(.75,.2,t)*.9);side_c='#59665a'
            if i==2:k=mx('#ff7a24','#3a2c33',ss(.0,.5,t+.12*nz(P,3)));side_c='#2a1f26'
            if i==3:k=mx('#7f8cff','#f2fbff',ss(0,.9,t));side_c='#5a55c8'
            return mx_(k,hx(side_c),(P[:,2]<.13)*.85)
        T=teks(s,h,.16,.035,col,em=(lambda P,h=h:ss(.42,.0,P[:,1]/h)*.75) if i==2 else (lambda P:.42) if i==3 else 0);w=float(np.ptp(co(T)[:,0]));tf(T,(0,y0,0));o=[T]
        if i==0:
            for k in range(3):o.append(box(w+.7,.13,.34,wood(lt('#b98a52',.06*k),1,0),(0,.32,-.32+.33*k),b=.03))
            for g in(-1,0,1):o.append(box(.2,.3,.95,wood('#8f643a',1,2),(g*w*.42,.12,0),b=.03))
            for g in(-1,1):
                x=g*(w/2+.75);o+=leafy('#5fae4c',(x,.3,.1),.34,8+g,70,.2)
                for q in range(6):a=q*1.05;o+=flower((x+.3*K(a),.58+.1*S(a*2),.1+.28*S(a)),['#ff6f9a','#ffe06a','#ffffff'][q%3],1.5)
            o+=[ball((.2,.23,.2),lambda P:mx('#5a3820','#8a5c34',ss(-.2,.25,P[:,1])),(-w/2-.1,.2,.75),seg=12),ball((.19,.21,.19),lambda P:mx('#4f8a3a','#86bb52',ss(-.2,.25,P[:,1])),(-w/2+.3,.19,.9),seg=12)]
            for g,c in((.2,'#ff8a6a'),(.32,'#ffd257')):
                x=w*g;o.append(tf(join([surf([[(0,.05,0),(0,.05,0)],[(.3*K(q),.02,.3*S(q)),(.1*K(q+.63),.02,.1*S(q+.63))]],c,closed=False) for q in np.arange(5)*1.2566]+[ball((.1,.05,.1),lt(c,.2),(0,.04,0),seg=8)]),(x,.02,1.0)))
        if i==1:
            stn=lambda P:mx_(mx('#6b716f','#a9aeab',np.clip(.5+.8*nz(P,3)+.4*nz(P,9),0,1)),hx('#5f9160'),ss(.1,.45,nz(P,1.6,2))*.8)
            for k in range(7):o.append(box(w/7+.12,.4,1.0+.1*(k%2),stn,((k-3)*(w/7+.1),.19,0),(0,.03*(-1)**k,0),b=.06))
            for g in(-1,1):o+=[rock(.42,'#8b938e',int(7+g),(1.1,.8,1),(g*(w/2+.75),.2,.2),'#5f9a5c',18),tube([(g*(w/2+.7),0,-.35),(g*(w/2+.7),1.3,-.35),(g*(w/2+.68),2.5,-.35)],.075,lambda P:mx('#86b356','#4f7a34',np.exp(-(((P[:,1]*2.2)%1-.5)/.12)**2)),seg=10,k=5),lathe([(.1,1.55),(.24,1.62),(.28,1.82),(.24,2.02),(.1,2.09)],'#ffcf7a',seg=16,k=2,loc=(g*(w/2+.7),.15,-.12),em=.85)]
        if i==2:
            for k in range(9):o.append(rock(.42+.14*(k%3),'#3f3139',k+60,(1.2,.7,1.1),((k-4)*(w/8.2),.12,.05*(-1)**k),None,16))
            for k in range(8):o.append(ball((.13,.07,.13),'#ff8a2a',((k-3.5)*(w/8),.27,.52+.05*(k%2)),seg=8,em=1))
        if i==3:
            o.append(lathe([(0,0),(.5,.0),(.52,.2),(.44,.36),(0,.4)],lambda P:mx('#4d529a','#8f9be8',ss(0,.4,P[:,1])),seg=36,k=2,sx=(w/2+.6)*2,sz=1.35))
            for k in range(9):
                a=k/8;x=(a-.5)*(w+.9);y=2.35+.55*S(a*PI)+.12*(-1)**k;s=.13+.07*(k%3);G=[(s*(1 if m%2==0 else .45)*S(m*PI/5),s*(1 if m%2==0 else .45)*K(m*PI/5)) for m in range(10)];o.append(mk([(0,0,.07),(0,0,-.07)]+[(p[0],p[1],0) for p in G],[(0,2+m,2+(m+1)%10) for m in range(10)]+[(1,2+(m+1)%10,2+m) for m in range(10)],'#fff0a8',(x,y,-.1),(0,0,.3*(k%3-1)),em=.9))
        fin(f'huruf{i}',o,ao=0,sharp=40);print(W[i],'lebar',round(w,2))
# ===== spot foto khas =====
def foto0():
    w=lambda P:mx('#a5763c','#e2b56c',np.clip(.5+.4*S_(np.arctan2(P[:,1]-1.95,P[:,0])*40)+.2*nz(P,4),0,1));o=[];q=np.linspace(0,2*PI,65)
    for r,z,t in((2.0,0,.075),(1.9,.07,.05),(2.07,-.07,.045)):o.append(tube(np.c_[r*K_(q),1.95+r*S_(q),z+.05*S_(q*9)],t,w,seg=8,k=1,round_=False))
    for j in range(26):a=j/26*2*PI;o.append(tube([(1.98*K(a)+.11*K(a+b),1.95+1.98*S(a)+.11*S(a+b),.13*S(b*1.0+0)) for b in np.linspace(0,2*PI,9)],.018,'#f0dca8',seg=5,k=1,round_=False))
    fc=['#ff6f9a','#ffffff','#ffb23d','#ff8f6a','#ffe06a'];rg=random.Random(3)
    for a0,a1,n in((-2.7,-1.95,6),(1.9,3.35,11),(-.35,.25,5)):
        for j in range(n):
            a=a0+(a1-a0)*j/(n-1);c=(2.02*K(a),1.95+2.02*S(a),.03);r=.2+.1*rg.random();o+=leafy(['#4f9a48','#6fb457','#3f8650'][j%3],c,r,j+int(a0*10)+50,34,.19,sway=.12)
            for m in range(3):b=rg.random()*6.28;o+=[tf(join(flower((0,0,0),fc[(j+m)%5],1.5+.9*rg.random(),sway=.1)),(c[0]+r*.8*K(b),c[1]+r*.8*S(b),c[2]+r*.85),(PI/2-.3,0,0))]
    for g in(-1,1):o+=[rock(.5,'#b5b0a4',int(20+g),(1.2,.75,1),(g*.95,.1,-.1),'#7db868',18),tube([(g*.42,3.88,0),(g*.42,2.4,.02),(g*.42,.93,.03)],.022,'#efe0b8',seg=6,k=2)]
    o+=[box(1.15,.08,.42,wood('#c9935a'),(0,.9,.03),b=.03)]
    for g,c in((-1,'#ffffff'),(1,'#ffd9e2')):
        G=[[(g*(1.62+.18*u+.14*S(v*5+g)),2.95-2.6*v,.1+.1*S(v*7+u*3)) for u in(-1,-.33,.33,1)] for v in np.linspace(0,1,16)];o.append(surf(G,lambda P,c=c:mx(lt(c,-.1),c,ss(.3,2.5,P[:,1])),closed=False,sway=lambda P:.35*ss(2.9,.4,P[:,1])))
    fin('foto0',o,ao=.5,dist=.6,ground=0)
def foto1():
    o=[];w='#a5885c';rg=random.Random(2)
    for k in range(17):x=-1.9+3.8*(k+.5)/17;L=2*math.sqrt(max(0,2.05**2-x*x));o.append(box(.215,.1,L,wood(lt(w,.14*rg.random()-.07),1,2),(x,0,0),b=.02))
    for k in range(15):o.append(box(1.75,.1,.28,wood(lt(w,.14*rg.random()-.07),1,0),(0,.004*(k%2),2.05+.3*k),(0,(rg.random()-.5)*.04,0),b=.02))
    for g in(-1,1):o.append(box(.12,.14,4.6,wood(lt(w,-.2),1,2),(g*.72,-.12,4.1),b=.02))
    red=lambda P:mx('#8f2a24','#d8523c',np.clip(.5+.5*nz(P,2),0,1))
    P8=[(1.98*K(a),1.98*S(a)) for a in np.linspace(PI/2+.5,PI*2.5-.5,9)]
    for x,z in P8:o+=[tube([(x,-2.6,z),(x,0,z),(x,.78,z)],.085,red,seg=10,k=1),ball((.1,.09,.1),'#2f2a30',(x,.82,z),seg=10)]
    for y in(.4,.68):o.append(tube([(x,y,z) for x,z in P8],.035,red,seg=7,k=4))
    for g in(-1,1):
        for z in(2.4,3.9,5.4,6.4):o+=[tube([(g*.82,-2.4 if z<6 else -.6,z),(g*.82,.62,z)],.06,wood(lt(w,-.15),1,1),seg=8,k=1)]
        o.append(tube([(g*.82,.55-.1*S(((z-1.95)/1.5%1)*PI),z) for z in np.linspace(1.95,6.4,19)],.028,'#d9c79a',seg=6,k=1))
        z=6.4;o+=[lathe([(.1,.62),(.2,.7),(.22,.9),(.16,1.02),(.05,1.08)],'#ffd98a',seg=12,k=2,loc=(g*.82,0,z),em=.85)]
        o.append(tube([(g*1.55,.0,-1.25),(g*1.5,1.9,-1.3),(g*1.25,3.15,-1.3)],.09,red,seg=12,k=4))
    o+=[tube([(x,3.1+.5*(abs(x)/2.1)**2.2,-1.3) for x in np.linspace(-2.1,2.1,15)],.1,'#2f2a30',seg=8,k=1),tube([(x,2.62,-1.3) for x in(-1.4,0,1.4)],.07,red,seg=8,k=1)]
    for j,(x,y) in enumerate([(-1.05,2.15),(-.52,1.85),(0,2.2),(.52,1.85),(1.05,2.15)]):c=['#ff7a3a','#ffd98a','#ff5a4a','#ffd98a','#ff7a3a'][j];o+=[tube([(x,2.62,-1.3),(x,y+.2,-1.3)],.012,'#2f2a30',seg=4,k=1),lathe([(.08,-.2),(.2,-.13),(.24,0),(.2,.13),(.08,.2)],lambda P,c=c:mx(c,'#fff0c0',ss(.15,0,np.abs(P[:,1]))*.7),seg=14,k=2,loc=(x,y,-1.3),em=.75),tube([(x,y-.2,-1.3),(x,y-.42,-1.3)],.02,'#ffcf5a',seg=5,k=1,sway=.05)]
    # teratai
    for j in range(17):
        a=.55+j*2.399;r=2.75+1.75*((j*7)%10)/10;x,z=r*S(a),r*K(a)
        if abs(x)<1.3 and z>0:continue
        s=.3+.2*((j*3)%5)/5;m=14;V=[(0,.03,0)]+[(s*K(q),.03+.02*S(q*3),s*S(q)) for q in np.linspace(.25,2*PI-.05,m)];o.append(mk(V,[(0,k,k+1) for k in range(1,m)],lambda P,j=j:mx('#3f7f4a',['#6fae5a','#5f9f63','#86bb5f'][j%3],np.clip(np.hypot(P[:,0],P[:,2])/.45,0,1)),(x,-1.36,z),(0,j,0),closed=False))
        if j%3==0:
            for ring_,n,up in((.2,8,.35),(.13,6,.75)):
                for q in range(n):b=q*2*PI/n+ring_*9;d=np.array([K(b)*K(up),S(up),S(b)*K(up)]);sd=np.array([-S(b),0,K(b)])*.055;p=np.array([x,-1.3,z]);L=.24;o.append(mk([p,p+d*L*.55+sd,p+d*L,p+d*L*.55-sd],[(0,1,2,3)],lambda P,p=p:mx('#fff2f6','#ff8fb5',np.clip((P[:,1]-p[1])/.22,0,1)),closed=False))
            o.append(ball((.05,.05,.05),'#ffd257',(x,-1.22,z),seg=7))
    fin('foto1',o,ao=.55,dist=.8)
def foto2():
    rg=random.Random(6);o=[];pal=['#7a5636','#9a7046','#5f422c','#b38a58','#6d4a40']
    for j in range(215):
        a=rg.random()*2*PI;b=.5+.5*K(a+PI/2);back=float(ss(.45,.95,b));y=.12+(.38+2.0*back)*rg.random();r=1.75+.26*(y/2.4)+.28*rg.random()-.05;L=.55+.6*rg.random();P=[]
        for u in np.linspace(-1,1,6):P.append(((r+.05*S(u*4+j))*K(a+u*L/r*.9),y+u*(rg.random()-.5)*.28+.03*S(u*5+j),(r+.05*S(u*4+j))*S(a+u*L/r*.9)))
        # belakang sarang ada di z negatif
        o.append(tube(P,[.02,.045,.05,.05,.04,.015],lt(pal[j%5],.2*rg.random()-.1),seg=5,k=1))
    for j in range(24):a=rg.random()*2*PI;b=.5+.5*K(a+PI/2);t=1.0+1.3*float(ss(.45,.95,b));p=np.array([1.95*K(a),t,1.95*S(a)]);o.append(tube([p-[0,.4,0],p,p+[.3*K(a)+.2*(rg.random()-.5),.35+.3*rg.random(),.3*S(a)]],[.04,.03,.008],pal[j%5],seg=6))
    o.append(lathe([(0,.1),(1.2,.12),(1.75,.25),(1.95,.1),(2.0,-.1)],lambda P:mx('#5f422c','#a88254',np.clip(.5+.5*S_(np.arctan2(P[:,2],P[:,0])*37+P[:,0]*20)*.6+.4*nz(P,4),0,1)),seg=30,k=3))
    for x,z,s,c in((-.95,-.75,1,'#ffb04a'),(1.0,-.7,.86,'#ff7a4a'),(.62,-1.12,.7,'#ffd98a')):o.append(lathe([(0,0),(.3*s,.1*s),(.42*s,.42*s),(.33*s,.82*s),(.12*s,1.04*s),(0,1.07*s)],lambda P,c=c,s=s:mx_(mx(lt(c,-.3),lt(c,.35),ss(0,1,P[:,1])),hx('#fff3cf'),ss(.2,.3,nz(P,5,s*9))),seg=20,k=3,loc=(x,.16,z),em=.28))
    for j in range(7):a=.5+j*.36 if j<4 else PI-.5-(j-4)*.36;o.append(rock(.4+.15*(j%2),'#40323a',j+80,(1.1,.7,1),(2.35*K(a),.05,2.2*S(a)*.95),None,14))
    for g in(-1,1):o+=[tube([(g*2.35,-.1,.6),(g*2.4,1.0,.6),(g*2.3,1.7,.62)],[.1,.07,.05],'#4b3a30',seg=8),lathe([(0,1.62),(.2,1.7),(.27,1.9),(.2,1.92),(0,1.86)],'#3a3038',seg=12,k=2,loc=(g*2.3,0,.62)),ball((.17,.13,.17),'#ff7a24',(g*2.3,1.92,.62),seg=10,em=1),lathe([(.12,1.95),(.14,2.05),(.07,2.25),(0,2.45)],lambda P:mx('#ff8a2a','#ffe98a',ss(2.4,1.95,P[:,1])),seg=8,k=2,loc=(g*2.3,0,.62),em=1,sway=.12)]
    fin('foto2',o,ao=.6,dist=.6,ground=0)
def foto3():
    o=[];n=54;G=[];c0=np.array([0,2.35]);R=2.05
    # bulan sabit terbuka ke atas-kanan; bibir bawah jadi tempat duduk
    for k in range(n):
        t=k/(n-1);a=-PI*1.32+t*PI*1.52;w=max(.012,S(t*PI)**.8)*.62;m=R-w*.55;cx,cy=m*K(a),c0[1]+m*S(a);G.append([(cx+w*.62*K(b)*K(a),cy+w*.62*K(b)*S(a),w*.55*S(b)) for b in np.linspace(0,2*PI,16,endpoint=False)])
    def mc(P):k=mx('#ffe9a0','#fffdf0',np.clip(.5+.8*nz(P,1.4),0,1));return mx_(k,hx('#ffcf6a'),ss(.18,.4,nz(P,2.6,5))*.5)
    o.append(surf(G,mc,cv=True,cap=True,em=.5));o+=[rock(.9,'#4d529a',31,(1.3,.55,1),(0,.1,-.05),'#6a78d8',22),rock(.5,'#4d529a',33,(1.2,.6,1),(1.15,.05,.2),'#6a78d8',16),rock(.45,'#4d529a',34,(1.2,.6,1),(-1.2,.05,.1),'#6a78d8',16)]
    def star(p,s,rz=0,c='#fff0a8',em=.9):
        q=[(s*(1 if m%2==0 else .46)*S(m*PI/5),s*(1 if m%2==0 else .46)*K(m*PI/5)) for m in range(10)];return mk([(0,0,s*.35),(0,0,-s*.35)]+[(a,b,0) for a,b in q],[(0,2+m,2+(m+1)%10) for m in range(10)]+[(1,2+(m+1)%10,2+m) for m in range(10)],c,p,(0,0,rz),em=em)
    for x,y0,y1,s,c in((-.95,3.98,3.1,.2,'#ffe98a'),(-.45,4.25,2.75,.15,'#8ffff0'),(.05,4.3,3.35,.24,'#fff6c8')):o+=[tube([(x,y0,0),(x,y1+s,0)],.01,'#d9d4ff',seg=4,k=1) if 0 else None,star((x,y1,0),s,.15,c)]
    for g in(-1,1):
        x=g*2.75;q=fuse([ball((.62,.34,.4),'#e9ecff',(0,.35,0),seg=16),ball((.42,.36,.36),'#ffffff',(-.42,.28,.05),seg=14),ball((.45,.3,.36),'#dfe4ff',(.45,.26,.02),seg=14)],.07,4,420,em=.16);o.append(tf(q,(x,.0,.25)));o.append(star((x,1.25+.25*g,-.2),.2,.3*g,'#ffd9f4'));o.append(tube([(x,.55,-.2),(x,1.05+.25*g,-.2)],.012,'#b8b4e8',seg=4,k=1))
    fin('foto3',o,ao=.35,dist=.6,ground=0)
# ===== isi pulau yang baru =====
def isi():
    bark=lambda a,b:(lambda P:mx(a,b,np.clip(.5+.5*nz(P*np.array([4,.8,4]),1.6)+.25*S_(np.arctan2(P[:,2],P[:,0])*9+P[:,1]*3),0,1)))
    def roots(c,r=.75):return[tube([(.16*K(a),.35,.16*S(a)),(.45*r*K(a),.08,.45*r*S(a)),(r*K(a+.2),-.08,r*S(a+.2))],[.14,.1,.03],c,seg=7) for a in np.arange(6)*1.05]
    c=bark('#4a3424','#8a6a48');o=[tube([(0,-.1,0),(.05,.8,.03),(-.05,1.7,.05),(.05,2.5,0)],[.36,.25,.22,.17],c,seg=12,k=4)]+roots(c)
    for p in([(0,1.6,.04),(.7,2.3,.2),(1.2,2.9,.3)],[(-.03,1.8,.05),(-.7,2.5,-.1),(-1.2,3.0,-.2)],[(0,2.0,0),(.1,2.7,-.7),(.1,3.1,-1.1)],[(0,2.1,0),(-.1,2.8,.7),(0,3.2,1.0)]):o.append(tube(p,[.13,.09,.04],c,seg=8,k=4))
    for j,(p,r) in enumerate([((0,3.75,0),1.05),((1.15,3.25,.3),.8),((-1.15,3.3,-.2),.82),((.15,3.2,-1.1),.75),((0,3.3,1.05),.78),((.65,4.05,-.45),.6),((-.6,4.1,.4),.62)]):o+=leafy(['#4c8f3f','#5fa348','#6fb250'][j%3],p,r,j+70,150,.27,sway=.3)
    fin('tree0',o,ao=.62,dist=1.0,ground=0)
    c=bark('#3a2c28','#6f5548');o=[tube([(0,-.1,0),(.25,.7,0),(-.05,1.5,.1),(-.4,2.3,0),(-.1,3.2,-.05)],[.34,.24,.19,.14,.07],c,seg=12,k=5)]+roots(c)
    for p in([(.0,1.4,.1),(.7,1.75,.25),(1.25,1.8,.2)],[(-.35,2.2,0),(-1.0,2.45,-.3),(-1.5,2.45,-.35)],[(-.3,2.6,0),(.2,2.75,-.6),(.45,2.8,-1.0)]):o.append(tube(p,[.1,.07,.03],c,seg=8,k=4))
    def pad(p,r,s):
        rg=random.Random(s);V=[];F=[];C=[];n=int(300*r*r)
        for i in range(n):
            q=i*2.39996;k=math.sqrt((i+.5)/n);b=np.array(p)+[r*k*K(q),.3*r*(1-k*k)-.05,r*k*S(q)*.85];kk=lt('#2f6a45',.35*rg.random()-.05+.12*(1-k))
            for m in range(3):a=rg.random()*7;L=.17+.1*rg.random();d=np.array([K(a)*.7,.75,S(a)*.7])*L;sd=np.array([-S(a),0,K(a)])*.018;t=len(V);V+=[b-sd,b+sd,b+d];C+=[lt(kk,-.25),lt(kk,-.25),lt(kk,.15)];F.append((t,t+1,t+2))
        return[ball((r,.2*r,r*.85),'#24503a',(p[0],p[1]-.02,p[2]),seg=16,sway=.12),mk(V,F,lambda P:np.array(C),closed=False,sway=.15)]
    for s,(p,r) in enumerate([((-.1,3.25,-.05),.85),((1.25,1.9,.2),.72),((-1.5,2.55,-.35),.78),((.45,2.9,-1.0),.6),((-.5,2.75,.55),.5)]):o+=pad(p,r,s)
    fin('tree1',o,ao=.6,dist=.8,ground=0)
    c=bark('#7f7ac8','#e4e0ff');o=[tube([(0,-.1,0),(-.12,.8,.05),(.12,1.7,0),(0,2.6,.05)],[.3,.2,.17,.12],c,seg=12,k=4)]+roots(c,.65);rg=random.Random(9);tips=[]
    for j in range(7):a=j*.9+.2;L=1.0+.4*rg.random();y=1.7+.14*j;p=[(0,y,0),(L*.55*K(a),y+.55,L*.55*S(a)),(L*1.1*K(a),y+.75+.25*rg.random(),L*1.1*S(a))];o.append(tube(p,[.09,.06,.02],c,seg=7,k=4));tips.append(p[-1])
    tips.append((0,3.1,.05))
    for j,p in enumerate(tips):o+=leafy(['#5b6ae0','#7a5cd8','#4f8ae0'][j%3],p,.5,j+90,58,.24,em=0,sway=.25)
    for j in range(26):p=tips[j%len(tips)];a=j*2.4;o.append(ball(.05+.02*(j%3),['#8ffff0','#ffe98a','#ff9ae6'][j%3],(p[0]+.52*K(a),p[1]-.1+.4*S(j*1.7),p[2]+.52*S(a)),seg=6,em=1,sway=.25))
    fin('tree3',o,ao=.45,dist=.7,ground=0)
    # payung pantai + kursi malas
    o=[tube([(0,-.2,0),(.12,1.4,0),(.22,2.55,0)],.04,'#f2ead8',seg=8,k=2)];G=[[(.22+r*K(q)*1.0,2.62-.5*r*r*.32+(.0 if r<1.6 else -.05*abs(S(q*4))),r*S(q)) for q in np.linspace(0,2*PI,48,endpoint=False)] for r in(.02,.5,1.0,1.4,1.66)]
    o+=[surf(G,lambda P:mx_(np.tile(hx('#fffaf0'),(len(P),1)),hx('#ff6a5a'),(np.floor((np.arctan2(P[:,2],P[:,0]-.22)+PI)/(PI/4)+.02).astype(int)%2==0)*1.),cv=True,closed=False,mods=[('SOLIDIFY',dict(thickness=.03))]),ball(.06,'#ffd257',(.22,2.68,0),seg=8)]
    for g in(-1,1):
        q=[]
        for k in range(9):q.append(box(.62,.045,.13,wood('#c9935a'),(0,.36,-.62+k*.155),b=.012))
        for k in range(6):q.append(box(.62,.045,.13,wood('#c9935a'),(0,.42+.1*k,-.75-.1*k),(-.85,0,0),b=.012))
        q+=[box(.58,.06,1.25,['#5ac8c8','#ffd257'][g>0],(0,.41,0),b=.02),ball((.24,.09,.13),'#ffffff',(0,.85,-1.1),(-.8,0,0),seg=12)]+[tube([(x*.28,0,z),(x*.28,.36,z)],.035,'#8f643a',seg=6,k=1) for x in(-1,1) for z in(-.55,.55)];o.append(tf(join(q),(g*.85,0,.25),(0,-g*.12,0)))
    o+=[lathe([(0,0),(.2,.01),(.05,.05),(.05,.4),(.24,.42),(.24,.46),(0,.46)],wood('#b98350',1,1),seg=14,k=1,loc=(0,0,.45)),ball((.13,.14,.13),'#7fb85a',(0,.58,.45),seg=12),tube([(.02,.66,.45),(.08,.86,.42)],.012,'#ff6a8a',seg=5,k=1)]
    fin('payung',o,ao=.55,dist=.8,ground=0)
    # tiang basal + celah lahar
    o=[]
    for j in range(15):
        a=j*2.4;r=.3*math.sqrt(j);h=(3.1-.62*r*1.4)*(.75+.35*((j*5)%7)/7);x,z=r*K(a),r*S(a);G=[[(x+.3*k*K(q)+.06*y,y,z+.3*k*S(q)) for q in np.arange(6)*PI/3+.2*j] for y,k in((-.2,1),(h*.5,.97),(h,.93))];o.append(surf(G,lambda P,h=h:mx('#241c22','#6a565c',np.clip(ss(0,h,P[:,1])*.75+.35*nz(P,3),0,1)),cv=True,cap=True,mods=[('BEVEL',dict(width=.03,segments=1,limit_method='ANGLE'))]))
    for j in range(9):a=j*.7;o.append(ball((.16,.05,.16),'#ff7a24',(1.22*K(a),.03,1.22*S(a)),seg=8,em=1))
    fin('spire',o,ao=.6,dist=.6,ground=0,sharp=30)
    # tebing: batu besar bertumpuk per pulau
    for i,(c,m) in enumerate([('#857f73','#557f3c'),('#6b746f','#4a7547'),('#40353f',None),('#666bb0','#5a6fd0')]):fin(f'tebing{i}',[rock(1.7,c,i*5+51,(1.15,.95,1),(0,.7,0),m,38),rock(1.15,c,i*5+52,(1,1.15,1),(1.35,.5,-.4),m,28),rock(.9,c,i*5+53,(1.2,.7,1),(-1.45,.25,.5),m,24),rock(.55,c,i*5+54,(1,.8,1),(.7,.15,1.5),m,18)],ao=.7,dist=1.2,ground=0)
    # tumpukan batu dan penanda spot foto
    o=[];y=0
    for j,(r,s) in enumerate(((.42,1),(.33,2),(.26,3),(.19,4),(.12,5))):o.append(ball((r,r*.42,r*.9),lambda P,j=j:mx(lt('#6f756d',-.2+.06*j),'#969c92',np.clip(.5+.9*nz(P,4,j),0,1)),(.04*(-1)**j,y+r*.4,0),(0,j,.05*(-1)**j),seg=16));y+=r*.78
    fin('cairn',o,ao=.6,dist=.4,ground=0)
    dk='#2b333d';o=[tube([(.0,1.12,0),(.33*K(a),0,.33*S(a))],[.026,.02],dk,seg=6,k=1) for a in(.5,2.6,4.7)]+[box(.4,.27,.2,dk,(0,1.32,0),b=.04),box(.16,.08,.14,dk,(0,1.48,0),b=.02),tf(lathe([(0,0),(.095,0),(.1,.14),(.075,.15),(.07,.1),(0,.1)],'#4a5663',seg=16,k=1),(0,1.32,.1),(PI/2,0,0)),ball((.065,.065,.03),'#9fe0ff',(0,1.32,.2),seg=12,em=.5),ball(.025,'#ff4a4a',(.14,1.41,.1),seg=6,em=1)]
    fin('tripod',o,ao=.4,dist=.3,ground=0)
if __name__=='__main__':
    reset();k=sys.argv[1]
    for f in k.split(','):globals()[f]()
    done('i_'+k.split(',')[0])
