"""
Brandable .com finder v2 — hunts until it finds:
  - 1000 AVAILABLE short coined names (4-5 letters)   -> short_available.csv
  - 1000 AVAILABLE word-style names ("offbeat" vibe)  -> word_available.csv

Themes: business growth, helping businesses grow, legacy, luxury, fortune.
Includes phonetic respellings (climb->klymb, scale->skayl, c<->k, i<->y...).

Checks the official Verisign .com registry (RDAP, free, no API key).
404 = available to register right now. 200 = taken.

Run:  pip install requests
      python domain_finder.py
"""

import requests, time, csv, itertools
from concurrent.futures import ThreadPoolExecutor, as_completed

TARGET_SHORT = 1000     # available 4-5 letter names wanted
TARGET_WORD  = 1000     # available word-style names wanted
WORKERS      = 12

# ==================================================================
# POOL A — 4-5 LETTER COINED NAMES
# ==================================================================
ROOTS = [
    "grow","rise","lift","soar","climb","scale","surge","boost","bloom","thrive",
    "spire","ascend","summit","peak","apex","zenith","crest","vault","leap","sprout",
    "trade","merch","vend","deal","market","broker","firma","corp","venture","equity",
    "asset","profit","margin","yield","stock","ledger","fund","capital","wealth","coin",
    "legacy","fortune","empire","dynasty","crown","noble","royal","titan","magnate","tycoon",
    "estate","heir","honor","laurel","regal","grand","prime","elite","major","forte",
    "serve","assist","guide","mentor","consult","advise","support","craft","build","forge",
    "power","vigor","might","trust","anchor","solid","steady","pillar","strong","bold",
    "smart","sharp","bright","clever","wise","keen","lumen","clear","vivid","sage",
    "flow","flux","pace","tempo","pulse","drive","motion","glide","swift","momentum",
    "luxe","plush","velvet","gold","silver","platinum","onyx","ivory","marble","pearl",
    "north","stone","oak","iron","steel","cedar","river","ridge","haven","harbor",
]
SUBS = [
    ("c","k"),("k","c"),("i","y"),("y","i"),("s","z"),("z","s"),
    ("f","ph"),("ee","ea"),("ea","ee"),("qu","kw"),("x","ks"),
    ("er","r"),("ai","ay"),("ow","au"),("oo","u"),("u","oo"),
    ("ck","k"),("le","l"),("or","ur"),("a","ah"),
]
SUFFIX = ["","a","o","r","x","z","y","io","ly","ra","vo","za","ix","on","us","eo"]
PREFIX = ["","u","o","e","i","a"]

def variants(word):
    yield word
    done={word}
    for old,new in SUBS:
        if old in word:
            for v in (word.replace(old,new,1), word.replace(old,new)):
                if v not in done:
                    done.add(v); yield v
    # double substitutions for extra volume
    base=list(done)
    for v in base[:6]:
        for old,new in SUBS[:8]:
            if old in v:
                vv=v.replace(old,new,1)
                if vv not in done:
                    done.add(vv); yield vv

def gen_short():
    seen=set()
    for root in ROOTS:
        for v in variants(root):
            for cut in (v[:4], v[:5]):
                for pre in PREFIX:
                    for suf in SUFFIX:
                        name=(pre+cut+suf).lower()
                        if 4<=len(name)<=5 and name.isalpha() and name not in seen:
                            seen.add(name); yield name

SHORT = list(itertools.islice(gen_short(), 20000))

# ==================================================================
# POOL B — WORD-STYLE NAMES ("offbeat" energy: real words, compounds,
# evocative pairings; meaning or near-meaning; growth/legacy/luxury)
# ==================================================================
MODS = [
    "off","up","over","ever","true","all","out","high","deep","pure",
    "bold","wild","calm","slow","fast","next","new","old","grand","noble",
    "north","gold","iron","oak","stone","wolf","lion","hawk","crown","royal",
    "prime","first","last","main","core","apex","peak","alpha","mega","ultra",
    "fine","rare","vast","keen","brave","bright","silent","hidden","open","honest",
]
BASES = [
    "beat","forge","craft","works","house","field","stack","front","scape","bound",
    "shift","spark","drift","grain","ridge","crest","stride","reach","trail","track",
    "bloom","grove","haven","arbor","manor","vault","ledger","mark","stamp","seal",
    "wing","sail","helm","oar","anchor","mast","tide","current","stream","summit",
    "story","script","ethos","creed","merit","honor","legacy","tenure","empire","estate",
    "growth","scale","rise","lift","gain","yield","value","worth","asset","margin",
]
def gen_word():
    seen=set()
    for a,b in itertools.product(MODS,BASES):
        for name in (a+b, b+a):
            if 6<=len(name)<=12 and name.isalpha() and name not in seen:
                seen.add(name); yield name
WORD = list(gen_word())

print(f"Candidates: {len(SHORT)} short (4-5 letters), {len(WORD)} word-style.")

# ==================================================================
# RDAP CHECK
# ==================================================================
RDAP="https://rdap.verisign.com/com/v1/domain/{}.com"
session=requests.Session()

def check(name):
    try:
        r=session.get(RDAP.format(name),timeout=10)
        if r.status_code==404: return name,"AVAILABLE"
        if r.status_code==200: return name,"TAKEN"
        return name,f"ERROR({r.status_code})"
    except requests.RequestException as e:
        return name,f"ERROR({type(e).__name__})"

def hunt(candidates, target, label, outfile):
    available, results = [], []
    checked=0
    print(f"\n--- Hunting {target} available {label} names ---")
    for start in range(0,len(candidates),60):
        chunk=candidates[start:start+60]
        with ThreadPoolExecutor(max_workers=WORKERS) as pool:
            for fut in as_completed([pool.submit(check,n) for n in chunk]):
                name,status=fut.result(); checked+=1
                results.append((name+".com",status))
                if status=="AVAILABLE":
                    available.append(name+".com")
                    print(f"  [{len(available):>4}/{target}]  >>> {name}.com  -- AVAILABLE", flush=True)
        print(f"  ---- progress: checked {checked:>5} | found {len(available):>4}/{target} ----", flush=True)
        if len(available)>=target: break
        time.sleep(0.4)
    with open(outfile,"w",newline="") as f:
        w=csv.writer(f); w.writerow(["domain"]); w.writerows([[d] for d in available])
    return available,results

def main():
    avail_s,res_s=hunt(SHORT,TARGET_SHORT,"4-5 letter","short_available.csv")
    avail_w,res_w=hunt(WORD,TARGET_WORD,"word-style","word_available.csv")
    with open("all_results.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["domain","status"]); w.writerows(res_s+res_w)
    print("\n"+"="*55)
    print(f"DONE. {len(avail_s)} short + {len(avail_w)} word-style AVAILABLE.")
    print("Files: short_available.csv / word_available.csv / all_results.csv")
    print("Availability is live — register favorites quickly and")
    print("confirm at your registrar before relying on this list.")

if __name__=="__main__":
    main()