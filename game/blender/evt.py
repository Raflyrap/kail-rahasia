# perabot event: papan nama 3D besar, pelampung sudut berlampu, pelampung tali
import sys;sys.path.insert(0,'/home/user/mancing/blender')
from lib import *
import isle3d as I
if __name__=='__main__':
    reset()
    def warna(h,a,b,s):
        def f(P):return mx_(mx(a,b,ss(.02*h,.95*h,P[:,1])),hx(s),(np.abs(P[:,2])<.17)*.9)
        return f
    A=I.teks('PEMBURU',1.25,.2,.05,warna(1.25,'#2fb8c4','#eafffb','#176a8c'),em=.34);B=I.teks('PUTRI DUYUNG',2.0,.28,.06,warna(2.0,'#ff7f5c','#fff0c8','#a8345c'),em=.34)
    wb=float(np.ptp(co(B)[:,0]));wa=float(np.ptp(co(A)[:,0]));tf(B,(0,0,0));tf(A,(0,2.55,0));o=[A,B];print('lebar',wb)
    # huruf dibikin dua muka: dari belakang kebaca juga karena papan selalu muter ke pemain
    sis=lambda P:mx('#e0574f','#ffc98a',ss(-.2,.9,P[:,1]))
    for g in(-1,1):
        x=g*(wa/2+1.3);o.append(tube([(g*(wa/2+.45),3.1,0),(x,3.25,0),(x+g*.9,3.05,0),(x+g*1.7,2.75,0)],[.05,.075,.06,.02],'#ffc93d',seg=8,k=5,em=.3));o.append(ball(.2,'#fff4fb',(x,3.28,.05),seg=14,em=.7))
        e=np.array([g*(wb/2+.35),1.0,0]);o.append(fan([e+[0,.28,0],e,e-[0,.28,0]],[e+[g*1.0,1.35,0],e+[g*1.75,.75,0],e+[g*1.15,.0,0],e+[g*1.75,-.75,0],e+[g*1.0,-1.2,0]],'#e0574f','#ffe0a0',n=30,m=7,wave=.05,sc=.04,em=.3))
    o.append(tube([(x*wb/2,-.42-.14*K(x*PI/2)+.05*S(x*14),0) for x in np.linspace(-1,1,41)],.085,'#35c9c0',seg=8,k=2,em=.3))
    for x in np.linspace(-.9,.9,9):o.append(ball(.13,'#fff4fb',(x*wb/2,-.42-.14*K(x*PI/2)-.17,.06),seg=12,em=.7))
    fin('duyungnama',o,ao=0,sharp=40)
    # pelampung sudut: gelang anyaman, tiang, lentera kerang, bendera sirip
    p=[lathe([(0,-.55),(.75,-.5),(1.05,-.15),(1.05,.15),(.8,.42),(.3,.5),(0,.5)],lambda P:mx_(mx('#d8404a','#ff7a62',ss(-.4,.4,P[:,1])),hx('#fff6e4'),ss(.2,.5,S_(np.arctan2(P[:,2],P[:,0])*4))),seg=48,k=4),
       tube([(1.02*K(a),.0+.03*S(a*8),1.02*S(a)) for a in np.linspace(0,2*PI,49)],.075,'#caa36a',seg=7,k=1,round_=False),lathe([(.13,.45),(.11,1.4),(.09,2.9)],lambda P:mx('#8a5a30','#c9935a',.5+.5*S_(P[:,1]*20)),seg=12,k=2),
       lathe([(.05,2.85),(.34,2.98),(.42,3.3),(.30,3.62),(.05,3.72)],'#ffe6a8',seg=20,k=4,em=1),lathe([(.5,3.62),(.34,3.8),(.12,4.02),(.02,4.2)],lambda P:mx('#c9364a','#ff9a6a',ss(3.6,4.2,P[:,1])),seg=20,k=3),lathe([(.36,2.8),(.4,2.88),(.36,2.96)],'#c98a2a',seg=20,k=2)]
    for j in range(6):a=j*PI/3;p.append(tube([(.38*K(a),2.92,.38*S(a)),(.47*K(a),3.3,.47*S(a)),(.4*K(a),3.66,.4*S(a))],.028,'#c98a2a',seg=6,k=3))
    p.append(fan([(.08,2.5,0),(.08,2.1,0),(.08,1.7,0)],[(1.25,2.62,0),(.95,2.15,0),(1.25,1.62,0)],'#2aa7a0','#a6f7e2',n=16,m=6,wave=.05,em=.12));fin('duyungtiang',p,ao=.4,sharp=50)
    fin('duyungapung',[ball((.34,.27,.34),lambda P:mx_(np.tile(hx('#ff7a62'),(len(P),1)),hx('#fff6e4'),ss(.05,.09,.13-np.abs(P[:,1]))),seg=16)],ao=.2)
    done('evt')
