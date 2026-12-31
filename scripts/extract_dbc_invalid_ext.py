"""B-75: 72 の拡張抽出。core（invalid/sna/unavail）以外の無効・故障・予約系の値定義を別カテゴリで集計する。"""
import re,glob,os,sys,collections
root=sys.argv[1]
cats={
 'core':r'invalid|\bsna\b|unavail|not[ _]?avail',
 'fault':r'fault|error|failure|defect|implausible|malfunction|\bfehler|st[oö]rung',
 'reserved':r'reserved|reserviert|not used|unused|spare',
 'unknown_init':r'unknown|\binit|undefined|not defined|no signal|signal not|ung[uü]ltig|nicht verf',
 'na':r'\bn/?a\b|not applicable|no data|not valid',
}
cre={k:re.compile(v,re.I) for k,v in cats.items()}
tot=collections.Counter();per={};examples=collections.defaultdict(list)
for f in sorted(glob.glob(root+'/opendbc/dbc/*.dbc')):
    c=collections.Counter();sigs=collections.defaultdict(set)
    for l in open(f,errors='ignore'):
        m=re.match(r'VAL_ (\d+) (\w+) (.*);',l)
        if not m: continue
        for v,d in re.findall(r'(-?\d+) "([^"]*)"',m[3]):
            hit=[k for k in cats if cre[k].search(d)]
            k=hit[0] if hit else None
            if k:
                c[k]+=1;sigs[k].add((m[1],m[2]))
                if len(examples[k])<8 and k!='core' and os.path.basename(f) not in [e[0] for e in examples[k]]:
                    examples[k].append((os.path.basename(f),m[2],v,d))
    per[os.path.basename(f)]=(c,{k:len(s) for k,s in sigs.items()})
    tot.update(c)
print('TOTAL rows',dict(tot))
nf=collections.Counter()
for f,(c,s) in per.items():
    for k in c: nf[k]+=1
print('files with category',dict(nf))
anyf=sum(1 for f,(c,s) in per.items() if c)
print('files with any',anyf,'of',len(per))
for k,v in examples.items():
    print(k);[print('  ',e) for e in v]
print('--- per-file (non-core only)')
for f,(c,s) in per.items():
    o={k:(c[k],s[k]) for k in c if k!='core'}
    if o: print(f,o)
for f in ['toyota_tss2_adas.dbc','toyota_2017_ref_pt.dbc','acura_ilx_2016_nidec.dbc','hyundai_2015_ccan.dbc','vw_mqb.dbc']:
    print(f,per.get(f))
