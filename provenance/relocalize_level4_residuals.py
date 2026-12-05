import numpy as np, math, json, pandas as pd
from sympy import primerange
c=1.75
primes=np.array(list(primerange(2,100001)),dtype=int)
D=json.load(open('/mnt/data/kazam_all/artifacts/level4_full_singularity_census.json'))['events']
ids=[102,105,109,111,120,122,148]

def term_grid(T,p):
 L=math.log(p); K=np.exp(-(L*L)/(c*c*np.log(T)**2)); return p**-0.5*K*np.cos(T*L)

def fields_base(T,P):
 u=np.zeros_like(T); F=np.full_like(T,2.0)
 for p in primes[primes<=P]:
  up=term_grid(T,int(p)); u+=up
  if p==2: F+=math.log(2)*np.abs(up)
  else:F+=math.log(int(p))*up
 return u,F

def comp_count(mask):
 # count true runs not touching window edges separately
 starts=np.flatnonzero(mask & ~np.r_[False,mask[:-1]])
 ends=np.flatnonzero(mask & ~np.r_[mask[1:],False])
 runs=list(zip(starts,ends))
 internal=[r for r in runs if r[0]>0 and r[1]<len(mask)-1]
 return len(runs),len(internal),runs

rows=[]
for eid in ids:
 e=D[eid-1]; P0=int(e['P0']);P1=int(e['P1']);
 # wide local window to suppress boundary-run artifacts; dt 0.0025
 lo=float(e['L'])-2.0; hi=float(e['R'])+2.0; dt=.0025; T=np.arange(lo,hi+dt/2,dt)
 u,F=fields_base(T,P0); mask=(u<0)&(F<0); prev_all,prev_int,_=comp_count(mask)
 changes=[]
 for q in primes[(primes>P0)&(primes<=P1)]:
  tq=term_grid(T,int(q)); u1=u+tq; F1=F+math.log(int(q))*tq; m1=(u1<0)&(F1<0); a,inn,runs=comp_count(m1)
  if inn!=prev_int or a!=prev_all:
    # focus whether change occurs near original event T/band: compare roots/run boundaries nearby
    changes.append((int(q),prev_all,a,prev_int,inn))
  u,F,mask=u1,F1,m1;prev_all,prev_int=a,inn
 print('\nEVENT',eid,'stored',e['P_crit'],'P gap',P0,P1,'base/final comp',changes[:20], 'nchanges',len(changes))
 # Print changes nearest stored Pcrit and all if manageable
 if changes:
  near=sorted(changes,key=lambda x:abs(x[0]-int(e['P_crit'])))[:10]
  print(' nearest',near)
 rows.append({'event_id':eid,'stored_q':e['P_crit'],'changes':changes})
json.dump(rows,open('/mnt/data/relocalized7_component_changes.json','w'),indent=2)
