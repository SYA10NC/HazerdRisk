import re,glob,os,sys,json,collections
root=sys.argv[1]
pat=re.compile(r'invalid|\bsna\b|unavail|not[ _]?avail|n/?a\b|signal[ _]?not|fault|error|failure|implausible|unknown|init',re.I)
core=re.compile(r'invalid|\bsna\b|unavail|not[ _]?avail',re.I)
res={}
for f in sorted(glob.glob(root+'/opendbc/dbc/*.dbc')):
    t=open(f,errors='ignore').read()
    msgs={};cur=None
    for l in t.splitlines():
        m=re.match(r'BO_ (\d+) (\w+): (\d+)',l)
        if m: cur=(int(m[1]),m[2]);msgs[cur]=[];continue
        m=re.match(r'\s*SG_ (\w+)',l)
        if m and cur: msgs[cur].append(m[1])
    nmsg=len(msgs)
    cnt=sum(1 for k,v in msgs.items() if any(re.search(r'counter|^cnt|alive|rolling',s,re.I) for s in v))
    chk=sum(1 for k,v in msgs.items() if any(re.search(r'checksum|crc|chksum|^chk',s,re.I) for s in v))
    vals=[]
    for l in t.splitlines():
        if l.startswith('VAL_ '):
            m=re.match(r'VAL_ (\d+) (\w+) (.*);',l)
            if not m: continue
            for v,d in re.findall(r'(-?\d+) "([^"]*)"',m[3]):
                if core.search(d): vals.append((int(m[1]),m[2],int(v),d))
    res[os.path.basename(f)]=dict(nmsg=nmsg,cnt=cnt,chk=chk,vals=vals)
json.dump(res,open(sys.argv[2],'w'))
print("file nmsg cnt chk n_invalid_vals nsig")
for k,v in res.items(): print(k,v['nmsg'],v['cnt'],v['chk'],len(v['vals']),len(set((a,b) for a,b,_,_ in v['vals'])))
print(sum(len(v['vals']) for v in res.values()))
