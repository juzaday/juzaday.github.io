import json,sys,os
raw,out=sys.argv[1],sys.argv[2]
JS=[(1,1),(2,142),(2,253),(3,93),(4,24),(4,148),(5,83),(6,111),(7,88),(8,41),(9,93),(11,6),(12,53),(15,1),(17,1),(18,75),(21,1),(23,1),(25,21),(27,56),(29,46),(33,31),(36,28),(39,32),(41,47),(46,1),(51,31),(58,1),(67,1),(78,1)]
def juz(s,a):
    j=1
    for i,st in enumerate(JS):
        if (s,a)>=st: j=i+1
    return j
def load(d,s):
    m={}
    for e in json.load(open(f'{raw}/{d}/{s}.json',encoding='utf-8')):
        if e.get('surah',s)==s: m[int(e['ayah'])]=(e.get('text') or '').strip()
    return m
MS={(e['chapter'],e['verse']):e['text'] for e in json.load(open(f'{raw}/ms/ms.json',encoding='utf-8'))['quran']}
J={j:{"j":j,"v":[]} for j in range(1,31)}
IK={j:{} for j in range(1,31)}
surahs=[];total=0;miss_m=0;miss_i=0
for s in range(1,115):
    c=json.load(open(f'{raw}/en/{s}.json',encoding='utf-8'))
    surahs.append({"n":s,"t":c["transliteration"],"tr":c["translation"],"ar":c["name"],"c":c["total_verses"],"ty":c["type"]})
    mk=load('mukh',s); ik=load('ik',s)
    prev=None;prev_a=None
    for v in c["verses"]:
        a=v["id"];j=juz(s,a);total+=1
        m=mk.get(a,"")
        if not m: miss_m+=1
        J[j]["v"].append({"s":s,"a":a,"ar":v["text"],"en":v["translation"],"ms":MS.get((s,a),""),"mk":m})
        t=ik.get(a,"")
        if not t: miss_i+=1
        if t and t==prev: IK[j][f"{s}:{a}"]={"see":prev_a}
        elif t: IK[j][f"{s}:{a}"]={"t":t}; prev=t; prev_a=a
for j in range(1,31):
    json.dump(J[j],open(f'{out}/data/juz/{j}.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    json.dump(IK[j],open(f'{out}/data/ik/{j}.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
json.dump(surahs,open(f'{out}/data/surahs.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print("verses",total,"missing mukhtasar",miss_m,"missing ibn kathir",miss_i)
print("juz verse counts",[len(J[j]["v"]) for j in range(1,31)])
