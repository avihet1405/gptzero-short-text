import json,re,glob,random,subprocess
random.seed(20261228)
B='texts/'
rows=[json.loads(l) for f in [B+'texts/literary-and-public/candidates.jsonl']+sorted(glob.glob(B+'texts/formal-and-institutional/downloads/part_*.jsonl')) for l in open(f)]+json.load(open(B+'scan/pool2.json'))
def cut(t):
    t=re.sub(r'\s+',' ',t).strip(); s=re.split(r'(?<=[.!?])\s+',t)
    for i in random.sample(range(len(s)),len(s)):
        a=b=None; w=[]
        for x in s[i:]:
            w.append(x); k=len(' '.join(w).split())
            if a is None and 50<=k<=70: a=' '.join(w)
            if a is None and k>70: break
            if 185<=k<=215: b=' '.join(w); break
            if k>215: break
        if a and b: return a,b
import collections
def english(t):
    w=t.lower().split(); return sum(x in('the','of','and','to') for x in w)/max(1,len(w))>0.08
rows=[r for r in rows if english(r['text'])]
by={}
for r in rows: by.setdefault(r['genre'],[]).append(r)
gs=sorted(by); random.shuffle(gs); out=[]; n=0
for g in gs:
    if n==8: break
    if g=='poetry': continue   # line breaks would be lost
    L=by[g][:]; random.shuffle(L)
    for r in L:
        c=cut(r['text'])
        if c:
            for tag,x in zip(('S','L'),c): out.append(dict(id=f'len-h{n}-{tag}',genre='LEN human: '+g,title=r['title'][:80],source_url=r['source_url'],published=str(r.get('published') or r.get('date') or r.get('year') or r.get('publication_date') or ''),text=x))
            n+=1; break
for k,p in enumerate(['a personal essay about learning to cook from a grandparent','a press release from a city announcing a new library branch','a short fable about a fox and a well','an explanation for general readers of how tides work']):
    for t in range(4):
        x=subprocess.run(['claude','-p',f'Write {p}, about 260 words, plain prose paragraphs, no title or headings. Output only the text.','--model','sonnet','--output-format','text'],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout
        open(f'ai_{k}_{t}.txt','w').write(x); t2=re.sub(r'\s+',' ',x).strip(); s=re.split(r'(?<=[.!?])\s+',t2); w=[];a=b=None
        for y in s:
            w.append(y); q=len(' '.join(w).split())
            if a is None and 50<=q<=70: a=' '.join(w)
            if 185<=q<=215: b=' '.join(w); break
        if a and b: break
        print('AI text',k,'attempt',t,'could not be cut to size; asking again (not yet scanned)')
    if a and b:
        for tag,z in zip(('S','L'),(a,b)): out.append(dict(id=f'len-a{k}-{tag}',genre='LEN ai',title=p,source_url='',text=z))
open('queue.jsonl','w').write('\n'.join(map(json.dumps,out))+'\n')
for o in out: print(o['id'],len(o['text'].split()),o['genre'],'|',o['title'][:60])
print('total words',sum(len(o['text'].split()) for o in out))
