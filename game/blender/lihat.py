# lihat gabungan karakter: python lihat.py lalu node view.js <T> out.png "m0..,f0.." kolom W H ry rx
import re;T='/tmp/claude-0/s/133060213620/scratchpad'
h=open(T+'/view.html').read();r=open('/home/user/mancing/rakit.js').read()
h=h.replace("\nwindow.go=","\nconst{max,min,hypot:hyp}=Math;\n"+r+"\nconst G0=G,LK=n=>/^[mf][0-4x]{17}$/.test(n);\nwindow.go=",1).replace("new T3.Mesh(G(n),m)","new T3.Mesh(LK(n)?lookG(lkPar(n),n[0]):G(n),m)")
open(T+'/view.html','w').write(h)
