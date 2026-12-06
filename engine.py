e=abs;d=sum;i=len;h=bool;c=int;U=enumerate;A=range;import json as j,os,urllib.request,zlib,base64;L=c.bit_count;R=[];J=['xx']*35
for F in A(8):
	W=9*F//2;R+=A(W+3,W-1,-1)
	for H in A(4):J[W+3-H]=chr(97+(H<<1|F&1))+str(F+1)
O=256|1<<17|1<<26;I=(1<<35)-1;Z=15<<31|15;B=4,5,-4,-5
def A2(pos,plies=0):
	F,G,H=pos.split();C=D=E=0
	for(I,A)in U(F):
		B=1<<R[I]
		if A in'bB':C|=B
		if A in'wW':D|=B
		if A in'BW':E|=B
	return C,D,E,G=='w',c(H),plies
def V(b,w,k,sd):
	L,H=(b,w)if sd==0 else(w,b);M=L|H;J=I&~(M|O);N=L&~k;P=L&k;K=[];Q=B[sd*2:sd*2+2];D=0
	for(G,T)in((N,0),(P,1)):
		for A in B if T else Q:
			if A>0:C=G&H>>A&J>>2*A
			else:C=G&H<<-A&J<<-2*A&I
			D|=C
	if D:
		while D:E=D&-D;F=E.bit_length()-1;D^=E;l(K,F,F,k>>F&1,sd,M&~E,H,0)
		return K
	for(G,R)in((N,0),(P,1)):
		for A in B if R else Q:
			if A>0:C=G&J>>A
			else:C=G&J<<-A&I
			while C:E=C&-C;F=E.bit_length()-1;C^=E;S=F+A;U=not R and Z>>S&1;K.append(F|S<<6|U<<12)
	return K
def l(out,start,sq,kg,sd,occ,them,taken):
	F=taken;E=start;D=out;G=False
	for H in B if kg else B[sd*2:sd*2+2]:
		J=sq+H;A=sq+2*H
		if not 0<=A<35:continue
		K=1<<A;C=1<<J
		if not(occ|O)>>A&1 and them&C:
			G=True;I=F|C;L=not kg and Z&K
			if L:D.append(E|A<<6|4096|I<<13)
			else:l(D,E,A,kg,sd,occ&~C,them&~C,I)
	if not G and F:D.append(E|sq<<6|F<<13)
def A3(b,w,k,sd):
	E,F=(b,w)if sd==0 else(w,b);D=I&~(E|F|O);G=0
	for(C,H)in((E&~k,B[sd*2:sd*2+2]),(E&k,B)):
		for A in H:
			if C:
				if A>0:
					if C&F>>A&D>>2*A:return 2
					G|=C&D>>A
				else:
					if C&F<<-A&D<<-2*A&I:return 2
					G|=C&D<<-A&I
	return h(G)
def f(b,w,k,sd,q,gp,m):
	G=m&63;H=m>>6&63;A=m>>13;B=1<<G;C=1<<H
	if sd==0:E=b^B|C;F=w&~A
	else:E=b&~A;F=w^B|C
	D=k&~A
	if k&B:D^=B|C
	elif m>>12&1:D|=C
	return E,F,D,sd^1,0 if A else q+1,gp+1
D=1e5;M=128;g=24;S=(1<<48)-1;o=[0]*65536;p=[None]*65536;T=0;X=0;E=False;q=[[0,0]for A in A(M)];r=[0]*2450
def A4(moves,k,sd,ply,ttm):
	def A(m):
		E=m&63;F=m>>6&63;A=m>>13;C=m>>12&1;B=m&S
		if ttm is not None and B==ttm&S:return 1<<60
		if A:return(1<<59)+L(A)*16+L(A&k)*4+C
		if C:return 1<<58
		D=q[ply]
		if B==D[0]&S:return(1<<57)+2
		if B==D[1]&S:return(1<<57)+1
		return min(r[sd*1225+E*35+F],1<<50)
	return sorted(moves,key=A,reverse=True)
def N(P,depth,alpha,beta,ply):
	L=beta;C=ply;B=alpha;A=depth;G,H,I,J,O,j=P;global T,E;T+=1
	if X and T>=X:E=True;return 0
	if O>=40:return 0
	if j>=400:return 0
	y=(G|H).bit_count()
	if y<=3 and(not(G|H)&~I or g<=3):return A1(G,H,I,J,O)<<8
	if(G,H,I,J)in RP:return 0
	if A<0:A=0
	z=O if O+A>=40 else 0;A0=j if j+A>=400 else 0;k=G,H,I,J,z,A0;Z=hash(k)&65535;s=p[Z]if o[Z]==k else None;l=None
	if s:
		A2,m,W,a=s;l=a
		if A2>=A:
			n=W-C if W>D-M else W+C if W<-(D-M)else W
			if m==0 or m==1 and n>=L or m==2 and n<=B:return n
	if A<=0:
		t=A3(G,H,I,J)
		if not t:return-D+C
		if t<2:return Y(G,H,I,J,O)
	Q=V(G,H,I,J)
	if not Q:return-D+C
	b=h(Q[0]>>13)
	if C>=M or A<=0 and not b:return Y(G,H,I,J,O)
	if not b and 0<A<3 and C and L==B+1:
		u=Y(G,H,I,J,O)
		if u+124*A<=B:return u
	Q=A4(Q,I,J,C,l);A5=B;F=-D-1;a=Q[0];v=True;A6=b and i(Q)==1
	if A>=4 and l is None and not b:A-=1
	A7=A if A6 else A-1
	RP.add((G,H,I,J))
	for(A8,R)in U(Q):
		c=f(*P,R);w=not R>>12;x=1 if w and A>=3 and A8>=4 else 0;d=A7
		if v:K=-N(c,d,-L,-B,C+1);v=False
		else:
			K=-N(c,d-x,-B-1,-B,C+1)
			if not E and x and K>B:K=-N(c,d,-B-1,-B,C+1)
			if not E and B<K<L:K=-N(c,d,-L,-B,C+1)
		if E:return 0
		if K>F:F=K;a=R
		if K>B:B=K
		if B>=L:
			if w:
				e=q[C]
				if R&S!=e[0]&S:e[1]=e[0];e[0]=R
				r[J*1225+(R&63)*35+(R>>6&63)]+=A*A+1
			break
	RP.discard((G,H,I,J))
	A9=F+C if F>D-M else F-C if F<-(D-M)else F;o[Z]=k;p[Z]=A,0 if A5<F<L else 1 if F>=L else 2,A9,a;return F
def A5(b,w,k,sd,budget=20000,maxdepth=20,q=0,gp=0):
	global T,X,E;F=V(b,w,k,sd)
	if not F:return None,0,0,0
	if i(F)==1:return F[0],0,1,0
	P=b,w,k,sd,q,gp;T=0;E=False;RP.clear();H=[[A,0]for A in F];K=F[0];I=0;L=0
	for G in A(1,maxdepth+1):
		X=0 if G==1 else budget;B=-D-1;O=True
		for C in H:
			Q=C[0];J=f(*P,Q)
			if O:C[1]=-N(J,G-1,-D-1,-B,1);O=False
			else:
				C[1]=-N(J,G-1,-B-1,-B,1)
				if not E and C[1]>B:C[1]=-N(J,G-1,-D-1,-B,1)
			if E:break
			if C[1]>B:B=C[1]
		if E:break
		H.sort(key=lambda r:r[1],reverse=True);K=H[0][0];I=H[0][1];L=G
		if I>=D-M:break
	return K,I,L,T
A6=11,-39,23,-34;A7=-16173,22471,-15326,-22065;n=zlib.decompress(base64.b85decode('4Z+Q7R8bIx(Qj9sd%M$g8&HXZfD@+y1v3&~(g%}_9jV|Cnm`PR>E!k~wRNrY0a*wvz;XbVhGPfZ#O_*(o-St**aEVQWVbEwR1AX(IVwuB0H+ucGDtna!XwRp6{?ZW{hc5NahTnGMzyiTWUI*~rK^oLYF%6aXML`=OnoKC(lYjQwa)Y?(GEf%f$rw2bW%~3cv!XM+<Uau!Qs)W6S-7VcO4xTpFG^Q<Dc7HJM7T1xp;fE<<GDZ3xO;nV-UkU1Fq-4nyRzvm4#(XC6GZz&w(9`gc3+LAS|lMT_F=xSQd7(dSYYQ^4J?3u6c=!yM>G;T8XS2Ih4aV36wzmXq%(oxjwp$@L>*BpLCeAQxiSs0N#i$DhDd#HhNa+{<trxtwSXk%^JY~+M>AMF?d)XeqB`-k^R&8O>lb3@@+HitLNyeF^!s+7ArrVOotD^`?L9hm+Q;V?_PYle7(Q=`s&H|$73#Y(|o^uy!!_'),-15);P=n[0];s=[P]
for A8 in n[1:]:P=P+A8&255;s.append(P)
k=list(s[564:596]);m=list(s[596:]);A9=k+m+[-A for A in k[::-1]]+[-A for A in m[::-1]]+[0]*21;Q=[d(s[A*141+B]+960<<16*A for A in A(4))+(A9[B]+1024<<64)for B in A(141)];t=[0]*35
for(G,K)in U(R):t[K]=G
C=[[0]*35 for A in A(8)]
for K in A(35):
	G=t[K];F=31-G
	for(H,a)in U((G,32+G,64+G,96+G)):C[H][K]=Q[a]
	for(H,a)in U((64+F,96+F,F,32+F)):C[H+4][K]=Q[a]
AA=4,9,14,19,24,29,34,37;AB=5,9,13,17,21;u=[d(A>=B for B in AA)for A in A(40)];v=[d(A>=B for B in AB)for A in A(25)];x=[0]*40;y=[0]*25
for w in A(40):
	for b in A(u[w]):x[w]+=Q[128+b]
for z in A(25):
	for b in A(v[z]):y[z]+=Q[136+b]
def AC(a):
	a+=[0]*5;D=[]
	for F in A(5):
		C=[0]*256
		for B in A(1,256):E=B&-B;G=F*8+E.bit_length()-1;C[B]=C[B^E]+a[G]
		D.append(C)
	return D
C=[B for A in C for B in AC(A)]
def Y(b,w,k,sd,q=0):
	F=(b|w).bit_count();G=x[q]+y[F]
	for(K,D)in U((b&~k,b&k,w&~k,w&k)):E=sd*20+K*5;G+=C[E][D&255]+C[E+1][D>>8&255]+C[E+2][D>>16&255]+C[E+3][D>>24&255]+C[E+4][D>>32&255]
	J=1024*(F+u[q]+v[F]);B=508728
	for H in A(4):
		I=(G>>16*H&65535)-J+A6[H]
		if I>0:B+=A7[H]*(32 if I>32 else I)
	if B>=0:B=B+512>>10
	else:B=-(-B+512>>10)
	return B+(G>>64&65535)-J+8
def AD(b,w,k,sd,m):
	A=m&63;C=m>>6&63;D=m>>13
	if not D:return J[A]+J[C]
	G,H=(b,w)if sd==0 else(w,b);I=(G|H)&~(1<<A);E=k>>A&1;M=B if E else B[sd*2:sd*2+2]
	def F(sq,left,occ2,path):
		B=left
		if sq==C and not B:return path
		for D in M:
			G=sq+D;A=sq+2*D
			if 0<=A<35 and B>>G&1 and not(occ2|O)>>A&1:
				H=1<<G;I=B&~H;K=path+J[A];N=not E and Z&1<<A
				if N:
					if A==C and not I:return K
				else:
					L=F(A,I,occ2&~H,K)
					if L:return L
	return F(A,D,I,J[A])
A0={}
RP=set()
def A1(b,w,k,sd,q):
	if q>=40:return 0
	B=b|w<<35|k<<70|sd<<105;A=A0.get(B)
	if A is None:A=bytearray([255])*40;A0[B]=A
	C=A[q]
	if C!=255:return C-127
	D=V(b,w,k,sd);E=-127 if not D else max(-A+(A>0)-(A<0)for B in D for C in[f(b,w,k,sd,q,0,B)]for A in[A1(*C[:5])]);A[q]=E+127;return E
def AE(state,budget,maxdepth=32):C=maxdepth;B=state;global g;A=L(B[0])+L(B[1]);g=A;C=1 if A<=3 else 16 if A<=6 else 14 if A<=8 else 12 if A<=14 else 10;return A5(*B[:4],budget,C,*B[4:])
def AF(st,g):
	A,B,C,G,D,L=st;H=V(A,B,C,G);I=i(H)
	if I<=1:return 0
	E=h(H[0]>>13);J=(A|B).bit_count();K=c(g.get('level',5)or 5)
	if E and I<=2:return 3000
	F=Y(A,B,C,G,D)
	if not E and e(F)<70:return 800
	return 5e4 if K<5 else 8e4
def AG():
	E=os.environ['MAKEFUN_ENV_URL']
	def C(path,body):
		A=urllib.request.Request(E+path,data=j.dumps(body).encode(),headers={'content-type':'application/json'})
		with urllib.request.urlopen(A)as B:return j.load(B)
	while True:
		A=C('/game',{})
		if A['status']=='done':break
		while A['status']=='your_move':B=A2(A['position'],A['plies']);F=V(*B[:4]);D=AF(B,A);G=F[0]if D==0 else AE(B,D)[0];H=AD(*B[:4],G);A=C('/move',{'game':A['game'],'move':H})
	return A
if __name__=='__main__':AG()
