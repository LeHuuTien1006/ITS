# Chay bang Python 3 va Node.js trong cung thu muc voi Demo_ITS.html
import subprocess, json, csv, os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
js = Path("Demo_ITS.html").read_text(encoding="utf8").split("<script>")[1].split("</script>")[0]
mock="""const fields={},document={getElementById(id){return fields[id]??={add(){},click(){this.onclick()}}}},Option=class{};"""
tests="""
const fs=require('fs');
for(let state of ['free','jam','block']){
 $('state').value=state;$('state').onchange();
 console.error(state,$('result').textContent,$('trace').innerHTML);
 if(process.env.FIG)fs.writeFileSync('../'+state+'.svg','<svg xmlns="http://www.w3.org/2000/svg" width="800" height="328">'+$('map').innerHTML+'</svg>');
}
$('reset').click();$('v').value=22.5;$('v').oninput();console.error($('result').textContent);
console.log(JSON.stringify((()=>[0,...Array.from({length:51},(_,i)=>5+i/2)].flatMap(v=>['time','km'].flatMap(m=>nodes.flatMap(s=>nodes.map(z=>[v,m,s,z,solve(s,z,m,v,false),solve(s,z,m,v,true)])))))()));
"""
rows=json.loads(subprocess.check_output(["node","-"],input=(mock+js+tests).encode()))
if rows:
 with open('Kiem_thu.csv','w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['CB_kmh_0_closed','mode','from','to','Dijkstra','A_star','D_nodes','A_nodes','optimal','check'])
  for v,m,s,z,d,a in rows:
   g={}
   for x,y,k in [('A','C',1),('C','B',3),('A','D',1.5),('D','E',2),('E','B',1.5),('A','F',2),('F','G',2),('G','B',2)]:
    if x=='C' and not v:continue
    g[x,y]=g[y,x]=(k if m=='km' else k*60/(v if x=='C' else 30))
   def best(x,used):
    if x==z:return 0
    return min((k+best(j,used+[j]) for (i,j),k in g.items() if i==x and j not in used),default=float("inf"))
   c=best(s,[s])
   for r in [d,a]:assert abs(c-r[m])<1e-8 and abs(sum(g[i,j] for i,j in zip(r["path"],r["path"][1:]))-c)<1e-8
   w.writerow([v,m,s,z,''.join(d['path']),''.join(a['path']),len(d['seen']),len(a['seen']),round(c,6),'OK'])
 print(len(rows))
