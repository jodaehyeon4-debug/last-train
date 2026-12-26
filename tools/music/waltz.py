# 막차 왈츠: 가락 하나를 다섯 장면에 맞게 편곡한다. MIDI로 쓰고 FluidR3 GM(MIT) 악기로 구워 이어 도는 mp3를 만든다
# 쓰는 법: python3 tools/music/waltz.py   필요한 것: fluidsynth, ffmpeg, fluid-soundfont-gm, numpy
import struct,subprocess,random,re,os,sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../static/assets/m');SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';TQ=480;PRE=.15;POST=.35
NN=dict(c=0,d=2,e=4,f=5,g=7,a=9,b=11)
def nn(s): m=re.match(r'([a-g])(#?)(\d)',s);return 12*(int(m[3])+1)+NN[m[1]]+(1 if m[2] else 0)
CH={'Am':(9,0,3,7),'Dm':(2,0,3,7),'Em':(4,0,3,7),'G':(7,0,4,7),'G7':(7,0,4,10),'C':(0,0,4,7),'F':(5,0,4,7),'E':(4,0,4,7),'E7':(4,0,4,10),'FM':(5,0,4,11),'Am7':(9,3,7,10)}
def mel(t):
    o=[];p=0
    for w in t.replace('|',' ').split():
        n,l=w.split('/');l=float(l)
        if n!='-':o.append((p,l,nn(n)))
        p+=l
    assert p==48,p
    return o
A=mel('e5/2 a5/1|c6/2 b5/1|a5/2 f5/1|d5/3|d5/2 g5/1|b5/2 a5/1|g5/2 e5/1|c5/3|c5/1 f5/1 a5/1|c6/2 a5/1|a5/1 g5/1 f5/1|e5/2 g#5/1|a5/2 c6/1|b5/1 g#5/1 e5/1|a5/3|-/3')
B=mel('e6/2 d6/1|d6/2 b5/1|c6/2 b5/1|g5/3|a5/1 c6/1 f6/1|e6/2 c6/1|d6/1 c6/1 a5/1|b5/3|e6/2 g6/1|e6/1 b5/1 g#5/1|c6/2 a5/1|a5/1 c6/1 f6/1|f6/1 e6/1 d6/1|b5/2 g#5/1|a5/3|-/3')
CA='Am Am Dm Dm G G7 C C F F Dm E7 Am E7 Am Am'.split();CB='C G Am Em F C Dm G C E7 Am F Dm E7 Am Am'.split()
SEC={'A':(A,CA),'B':(B,CB)}
# 악기끼리의 크기 맞춤(dB). 악기마다 따로 구워 잰 크기에서 정함
MIX=dict(dark={0:0,1:0,2:0,3:16,4:6},hall={0:0,1:10,2:10,3:2,4:15,5:2,6:7,9:20},platform={0:0,1:0,2:7,3:2,4:8,5:5,6:4,9:8},letter={0:0,1:1,2:-3},ending={0:5,1:-2,2:-1,3:3,4:0,5:-3,6:-1,7:0})
class Song:
    def __init__(s,n,bpm,form,tr=0,hum=9): s.n,s.bpm,s.form,s.tr,s.hum=n,bpm,form,tr,hum;s.ev=[];s.g=.55*10**(max(MIX[n].values())/20);s.R=random.Random(11);s.pr=[];s.bars=16*len(form)
    def ins(s,c,p,pan=64,vol=90,rev=60,cho=0): s.pr+=[bytes([0xC0|c,p]),bytes([0xB0|c,10,pan]),bytes([0xB0|c,7,vol]),bytes([0xB0|c,11,max(1,round(127*10**((MIX[s.n][c]-max(MIX[s.n].values()))/40)))]),bytes([0xB0|c,91,rev]),bytes([0xB0|c,93,cho])]
    def note(s,c,p,x,l,v,off=0):
        t=int(x*TQ)+off+(s.R.randint(-s.hum,s.hum) if s.hum else 0);t=max(0,t);v=max(1,min(127,int(v+s.R.uniform(-5,5))));p=p if c==9 else p+s.tr
        s.ev.append((t,1,bytes([0x90|c,p,v])));s.ev.append((max(t+30,int((x+l)*TQ)-8+off),0,bytes([0x80|c,p,0])))
    def each(s,reps):
        L=s.bars*3
        for r in range(reps):
            s.R.seed(11)  # 돌 때마다 똑같이 연주해야 이음매가 들리지 않는다
            for k,f in enumerate(s.form): yield r*L+k*48,k,SEC[f][0],SEC[f][1],f
    def lead(s,c,m,x0,v,oc=0,leg=1.02,bars=(0,16)):
        for p,l,n in m:
            if bars[0]*3<=p<bars[1]*3: s.note(c,n+12*oc,x0+p,l*leg,v+(5 if p%3==0 else 0)+4*np.sin(p/48*3.14))
    def render(s):
        ev=[(0,-1,b) for b in s.pr]+s.ev;ev.sort(key=lambda e:(e[0],e[1]));tr=b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/s.bpm))[1:];t=0
        def vl(n):
            o=[n&127];n>>=7
            while n:o.append(n&127|128);n>>=7
            return bytes(o[::-1])
        for a,_,b in ev: tr+=vl(a-t)+b;t=a
        tr+=vl(TQ*2)+b'\xff\x2f\x00';mid=f'/tmp/{s.n}.mid';wav=f'/tmp/{s.n}.wav'
        open(mid,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TQ)+b'MTrk'+struct.pack('>I',len(tr))+tr)
        subprocess.run(['fluidsynth','-ni','-q','-g',str(s.g),'-R','1','-C','1','-o','synth.reverb.room-size=.72','-o','synth.reverb.level=.55','-o','synth.reverb.damp=.35','-r','44100','-F',wav,SF,mid],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        L=s.bars*3*60/s.bpm;raw=subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout;x=np.frombuffer(raw,np.float32).reshape(-1,2)
        a=int((L-PRE)*44100);b=int((2*L+POST)*44100);y=x[a:b].copy();n0=int(L*44100);i0=n0+int((PRE-.12)*44100);y[i0:]=(lambda w:y[i0:]*(1-w)+y[i0-n0:len(y)-n0]*w)(np.clip(np.arange(len(y)-i0)/(.07*44100),0,1)[:,None].astype(np.float32));  # 끝을 처음과 겹쳐 이음매를 없앤다
        assert len(y)==b-a,(s.n,len(y),b-a)
        tmp=f'/tmp/{s.n}_c.f32';y.tofile(tmp);r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar','44100','-i',tmp,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);g=10**((s.lufs-I)/20);y*=g;pk=np.abs(y).max();
        if pk>.89: y=np.tanh(y/.89*1.0)*.89 if pk<1.3 else y*.89/pk
        y.tofile(tmp);os.makedirs(OUT,exist_ok=True);f=f'{OUT}/{s.n}.mp3';subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','44100','-i',tmp,'-c:a','libmp3lame','-b:a','96k',f],check=True)
        i1=int((PRE-.05)*44100);j=np.abs(y[i1]-y[i1+n0]).max()
        return f"{s.n}: {L:.4f}초, 처음 {I:.1f} LUFS, 봉우리 {pk:.2f}, 이음 차이 {j:.4f}, {os.path.getsize(f)//1024}KB"
def tri(c,lo): r=CH[c];return sorted(lo+((r[0]+i-lo)%12) for i in r[1:])
def root(c,lo): return lo+((CH[c][0]-lo)%12)
S=[]
# 1 불 꺼진 대합실: 태엽 소리함이 혼자 돈다
s=Song('dark',76,'AA',0,4);s.lufs=-21;s.ins(0,10,58,96,95);s.ins(1,48,64,62,90);s.ins(2,42,74,74,80);s.ins(3,11,44,52,100);s.ins(4,46,84,58,95)
for x,k,m,c,f in s.each(3):
    if k==0: s.lead(0,m,x,74,1)
    else: s.lead(3,m,x,54,0,1.4,(0,8));s.lead(0,m,x,66,1,1,(8,16))
    for b in range(16):
        q=x+b*3;v=tri(c[b],55)
        if b%2==0 or c[b]!=c[b-1]: s.note(2,root(c[b],36),q,3 if b%2 or b<15 and c[b+1]!=c[b] else 6,46)
        for n in v: s.note(1,n,q,3.1,36+4*np.sin(b))
        if k==0 and b%2==0:
            for i,n in enumerate(v): s.note(0,n+12,q+i,1.2,34)
        if k==1 and b%4==3:
            for i,n in enumerate(v+[v[0]+12]): s.note(4,n+12,q+i*.5,2,40)
S.append(s)
# 2 불 켜진 대합실: 역 앞 악사들의 왈츠
s=Song('hall',112,'ABA',0,10);s.lufs=-18;s.ins(0,71,56,92,62);s.ins(1,21,84,58,55,20);s.ins(2,0,48,74,55);s.ins(3,32,64,92,30);s.ins(4,48,70,46,80);s.ins(5,73,76,78,75);s.ins(6,45,40,66,60);s.ins(9,0,64,52,40)
for x,k,m,c,f in s.each(3):
    if k==0:s.lead(0,m,x,80)
    elif k==1:s.lead(1,m,x,86,0);s.lead(0,[(p,l,n-(9 if n%12 in(4,11,9) else 8)) for p,l,n in m if l>=2],x,54)
    else:s.lead(5,m,x,76,1);s.lead(0,m,x,58)
    for b in range(16):
        q=x+b*3;v=tri(c[b],57);r=root(c[b],33);s.note(3,r if b%2==0 or c[b]!=c[b-1] else r+7,q,1.1,78)
        for d in(1,2):
            for n in v:s.note(2,n,q+d,.42,50 if d==1 else 44)
        for n in v:s.note(4,n+(12 if k==1 else 0),q,3.05,36)
        if k:s.note(6,v[b%3]+12,q+1,.4,60);s.note(6,v[(b+1)%3]+12,q+2,.4,54)
        s.note(9,42,q+1,.1,40);s.note(9,42,q+2,.1,34)
        if k and b%4==3:s.note(9,81,q+2,.2,30)
S.append(s)
# 3 승강장: 바퀴 소리 같은 8분음표 위로 가락이 달린다
s=Song('platform',138,'ABAB',5,6);s.lufs=-18.5;s.ins(0,68,54,88,65);s.ins(1,45,38,84,55);s.ins(2,48,78,58,75);s.ins(3,43,64,92,40);s.ins(4,12,90,64,60);s.ins(5,60,72,72,80);s.ins(6,40,52,80,75);s.ins(9,0,64,70,45)
for x,k,m,c,f in s.each(3):
    if k==0:s.lead(0,m,x,78)
    elif k==1:s.lead(6,m,x,74);s.lead(5,[(p,3,root(c[p//3],48)+7) for p in range(0,48,3)],x,46)
    elif k==2:s.lead(6,m,x,76,0);s.lead(0,m,x,60,-1)
    else:s.lead(6,m,x,80);s.lead(5,m,x,62,-1)
    for b in range(16):
        q=x+b*3;v=tri(c[b],55);r=root(c[b],31);s.note(3,r,q,.9,82);s.note(3,r+(7 if b%2 else 12),q+1.5,.7,60)
        pt=[r+24,v[0],v[1],v[2],v[1],v[0]]
        for i,n in enumerate(pt):s.note(1,n,q+i*.5,.4,68 if i in(0,3) else 48)
        if k%2:
            for i in(1,2,4,5):s.note(4,v[i%3]+12,q+i*.5,.4,44)
        if k:
            for n in v:s.note(2,n+(12 if k==3 else 0),q,3.05,40+k*3)
        for i in range(6):s.note(9,70,q+i*.5,.1,50 if i in(0,3) else 26)
        s.note(9,36,q,.2,40+k*3)
        if b%8==7:s.note(9,81,q+1.5,.2,36)
S.append(s)
# 4 편지: 피아노 혼자, 뒤에 현이 들어온다
s=Song('letter',74,'AB',0,16);s.lufs=-20;s.ins(0,0,60,100,72);s.ins(1,48,68,56,90);s.ins(2,42,48,72,85)
for x,k,m,c,f in s.each(3):
    s.lead(0,m,x,66 if k==0 else 74,0,1.1)
    for b in range(16):
        q=x+b*3;v=tri(c[b],52);r=root(c[b],36);s.note(0,r,q,3,50)
        for i,n in enumerate([v[0],v[1],v[2],v[1]] if k==0 else [v[0],v[1],v[2],v[0]+12,v[2]]):s.note(0,n,q+(.75 if k==0 else .5)*(i+1)-(.25 if k==0 else 0),1.2,38)
        if k or b>=8:
            for n in v:s.note(1,n+(12 if k else 0),q,3.1,34+(8 if k else 0))
        if k:s.note(2,[v[2],v[1],v[0],v[1]][b%4]-(0),q,3.05,56)
S.append(s)
# 5 그믐역
s=Song('ending',90,'ABB',3,12);s.lufs=-17;s.ins(0,0,60,98,68);s.ins(1,48,66,84,85);s.ins(2,42,46,84,75);s.ins(3,46,86,76,85);s.ins(4,60,80,76,85);s.ins(5,71,50,80,75);s.ins(6,43,64,84,50);s.ins(7,73,72,66,85)
for x,k,m,c,f in s.each(3):
    if k==0:s.lead(0,m,x,72);s.lead(5,m,x,58,0,1.02,(8,16))
    elif k==1:s.lead(1,m,x,76);s.lead(0,m,x,62)
    else:s.lead(1,m,x,90);s.lead(4,m,x,72,-1);s.lead(7,m,x,58,0);s.lead(0,m,x,64,0)
    for b in range(16):
        q=x+b*3;v=tri(c[b],55);r=root(c[b],33);s.note(6,r,q,2.9,56+k*10);s.note(0,r+12,q,2.8,50)
        for i,n in enumerate(v+[v[0]+12,v[2]]):s.note(3 if k else 0,n,q+(i+1)*.5,1.2,46+k*5)
        for n in v:s.note(1,n,q,3.1,38+k*8)
        if k:s.note(2,[v[2],v[1],v[0]+12,v[2]][b%4],q,3.05,58+k*8)
S.append(s)
with ThreadPoolExecutor(4) as e:
    for r in e.map(lambda s:s.render(),[s for s in S if len(sys.argv)<2 or s.n in sys.argv[1:]]):print(r)
