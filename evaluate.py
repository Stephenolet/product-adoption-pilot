"""Simulate a cluster-randomized pilot and summarize changes by arm."""
import csv, random, statistics as st, math
from pathlib import Path
r=random.Random(43)
clusters=list(range(1,17)); r.shuffle(clusters)
treatment=set(clusters[:8]); rows=[]
for c in range(1,17):
 arm="pilot" if c in treatment else "comparison"
 cluster_effect=r.gauss(0,.4)
 for f in range(1,21):
  baseline=max(0,3+cluster_effect+r.gauss(0,.5))
  end=max(0,baseline+(0.35 if arm=="pilot" else .05)+r.gauss(0,.35))
  rows.append((c,f,arm,round(baseline,3),round(end,3)))
Path("outputs").mkdir(exist_ok=True)
with open("outputs/synthetic-pilot.csv","w",newline="",encoding="utf-8") as f:
 w=csv.writer(f); w.writerow(["cluster","farm","arm","baseline","endline"]);w.writerows(rows)
means={}
for c in range(1,17):
 subset=[a for a in rows if a[0]==c]
 means[c]=st.mean(a[4]-a[3] for a in subset)
a=[v for c,v in means.items() if c in treatment]
b=[v for c,v in means.items() if c not in treatment]
diff=st.mean(a)-st.mean(b)
se=math.sqrt(st.variance(a)/len(a)+st.variance(b)/len(b))
with open("outputs/pilot-summary.csv","w",newline="",encoding="utf-8") as f:
 w=csv.writer(f);w.writerow(["pilot_change","comparison_change","difference","cluster_SE"]);w.writerow([st.mean(a),st.mean(b),diff,se])
print(f"Difference in cluster mean changes: {diff:.3f}; SE {se:.3f}")
