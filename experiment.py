import csv, platform, random, statistics, sys, json
from pathlib import Path
from time import perf_counter_ns
from search import METHODS, rabin_karp

def inputs():
    for n in (1000,10000,100000):
        for m in (8,32,128):
            for k in (4,26):
                for seed in range(5):
                    rng = random.Random(seed)
                    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[:k]
                    def sample(size):
                        return ''.join(rng.choices(alphabet,k=size))
                    yield f'R{k}',n,m,seed,sample(n),sample(m)
            p = 'A'*(m-1)+'B'
            yield 'Fail',n,m,-1,'A'*n,p
            yield 'End',n,m,-1,'A'*(n-1)+'B',p

def count(name,t,p):
    # Wrap characters only for the untimed pass. ord() is not a comparison.
    stats = dict(search=0,prep=0,hits=0,collisions=0)
    class Char(str):
        def __eq__(self,other):
            stats['prep' if self.pattern and other.pattern else 'search'] += 1
            return str.__eq__(self,other)
        def __ne__(self,other):
            return not self.__eq__(other)
    def wrap(s,pattern):
        chars = {ch:Char(ch) for ch in set(s)}
        for ch in chars.values():
            ch.pattern = pattern
        return [chars[ch] for ch in s]
    args = wrap(t,False),wrap(p,True)
    pos = rabin_karp(*args,stats=stats) if name=='RK' else METHODS[name](*args)
    assert pos == t.find(p)
    return stats

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    cpu = platform.processor()
    if Path('/proc/cpuinfo').exists():
        cpu = next((s.split(':',1)[1].strip() for s in Path('/proc/cpuinfo').read_text().splitlines() if s.startswith('model name')),cpu)
    env = dict(cpu=cpu,os=platform.platform(),python=sys.version.split()[0])
    print('Python',env['python'],cpu,flush=True)
    (out/'environment.json').write_text(json.dumps(env,indent=2),encoding='utf8')
    rows = []
    names = list(METHODS)
    for num,(kind,n,m,seed,t,p) in enumerate(inputs()):
        answer = t.find(p)
        times = {a:[] for a in names}
        for f in METHODS.values():
            assert f(t,p)==answer
        for rep in range(7):
            k = (num+rep)%3
            for name in names[k:]+names[:k]:
                f = METHODS[name]
                start = perf_counter_ns()
                found = f(t,p)
                elapsed = perf_counter_ns()-start
                assert found==answer
                times[name].append(elapsed)
        for a in names:
            rows.append(dict(kind=kind,n=n,m=m,seed=seed,method=a,index=answer,
                **count(a,t,p),median_ms=statistics.median(times[a])/1e6,
                **{f'ns{i+1}':v for i,v in enumerate(times[a])}))
        if kind=='End':
            print(f'{num+1:3}/108 inputs checked   n={n:6}  m={m:3}',flush=True)
    summary = []
    groups = {}
    for row in rows:
        key = tuple(row[c] for c in ('kind','n','m','method'))
        groups.setdefault(key,[]).append(row)
    for key,g in groups.items():
        ts = [r['median_ms'] for r in g]
        summary.append(dict(zip(('kind','n','m','method'),key),ms=statistics.median(ts),
            low=min(ts),high=max(ts),**{c:statistics.median(r[c] for r in g) for c in ('search','prep','hits','collisions')}))
    for filename,data in [('raw.csv',rows),('summary.csv',summary)]:
        with (out/filename).open('w',newline='',encoding='utf8') as f:
            w = csv.DictWriter(f,fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
    print('PASS: 108 inputs x 3 methods x 7 timed runs = 2268 checks')
    print('n=100000, m=128    Naive (ms)    KMP (ms)     RK (ms)')
    for kind in ('R4','R26','Fail','End'):
        print(f'{kind:16}'+''.join(f"{r['ms']:12.4f}" for r in summary if r['kind']==kind and r['n']==100000 and r['m']==128))

if __name__=='__main__':
    run(Path(sys.argv[1] if len(sys.argv)>1 else 'rerun'))
