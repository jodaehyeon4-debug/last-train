import json,sys,os,subprocess,concurrent.futures as F
B='https://huggingface.co/datasets/hanshuo123i/polyhaven-textures-1k/resolve/main/'
L={}
for l in open('/root/w/mi.jsonl') if os.path.exists('/root/w/mi.jsonl') else open(os.path.expanduser('~/w/mi.jsonl')):
    d=json.loads(l);L[d['id']]=d
def job(u,o):
    if not os.path.exists(o): subprocess.run(['curl','-sfL','--retry','3',B+u,'-o',o])
def get(names,full):
    J=[]
    for n in names:
        if n not in L: print('no',n);continue
        t=L[n]['textures'];J.append((t['baseColor'][0],f'tex/{n}_c.jpg'))
        if full:
            for k,s in(('normalOpenGL','n'),('packedARM','m')):
                if k in t:J.append((t[k][0],f'tex/{n}_{s}.jpg'))
                else:print(n,'missing',k,list(t))
    with F.ThreadPoolExecutor(12) as ex:list(ex.map(lambda a:job(*a),J))
if __name__=='__main__':get(sys.argv[2:],sys.argv[1]=='full')
