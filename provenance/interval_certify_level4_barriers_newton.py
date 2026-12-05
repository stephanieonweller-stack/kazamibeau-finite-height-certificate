import pandas as pd, math, os, json, multiprocessing as mp_proc, sys
import mpmath as mp
from sympy import primerange
from pathlib import Path
ROOTP=Path(__file__).resolve().parents[1];ROOT=str(ROOTP);EVENTS=str(ROOTP/'data/kazamibeau_level4_interval_certificates_175.csv');BARR=str(ROOTP/'data/kazamibeau_event_time_u_wall_barrier_exact_175.csv');PRIMES=list(primerange(2,100001));CSTR='1.75'
def lo(x):return float(x.a)
def hi(x):return float(x.b)
def contains0(x):return lo(x)<=0<=hi(x)
def down(x):return math.nextafter(float(x),-math.inf)
def up(x):return math.nextafter(float(x),math.inf)
def point_u(T,q):
 iv=mp.iv;c=iv.mpf(CSTR);lt=iv.log(T);U=iv.mpf(0)
 for p in PRIMES:
  if p>=q:break
  P=iv.mpf(p);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));U+=amp*iv.cos(T*L)
 P=iv.mpf(q);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));return U,amp*iv.cos(T*L)
def box(T,q):
 iv=mp.iv;c=iv.mpf(CSTR);lt=iv.log(T);A=iv.mpf(2);U=iv.mpf(0);Up=iv.mpf(0)
 for j,p in enumerate(PRIMES):
  if p>=q:break
  P=iv.mpf(p);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));bb=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L);u=amp*C;ud=amp*(bb*C-L*S);U+=u;Up+=ud
  if j==0:
   if contains0(C):raise RuntimeError('u2 sign')
   A+=L*(u if lo(C)>0 else -u)
  else:A+=L*u
 P=iv.mpf(q);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));bb=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L);uq=amp*C;uqd=amp*(bb*C-L*S);return A,Up,L*uq,uqd
def cert(r):
 mp.iv.dps=35;eid=int(r['event_id_historical']);side=r['side'];q=int(r['q_exact']);seed=float(r['seed']);Lam=mp.iv.mpf([repr(down(r['lambda_lo'])),repr(up(r['lambda_hi']))]);rad=1e-4
 M=mp.iv.mpf([repr(seed),repr(seed)]);Y=mp.iv.mpf([repr(seed-rad),repr(seed+rad)])
 U0,uq0=point_u(M,q);fm=U0+Lam*uq0;A,Up,B,uqd=box(Y,q);der=Up+Lam*uqd
 if contains0(der):return {'event_id_historical':eid,'side':side,'certified':False,'failure_reason':f'derivative contains 0 {lo(der)} {hi(der)}'}
 N=M-fm/der
 if not (seed-rad<lo(N) and hi(N)<seed+rad):return {'event_id_historical':eid,'side':side,'certified':False,'failure_reason':f'Newton no inclusion {lo(N)} {hi(N)}'}
 F=A+Lam*B
 if lo(F)<=0:return {'event_id_historical':eid,'side':side,'certified':False,'failure_reason':f'F2 lower {lo(F)}'}
 return {'event_id_historical':eid,'side':side,'q_exact':q,'certified':True,'wall_seed':seed,'T_box_radius':rad,'T_root_enclosure_lo':lo(N),'T_root_enclosure_hi':hi(N),'lambda_lo_used':down(r['lambda_lo']),'lambda_hi_used':up(r['lambda_hi']),'u_T_lo':lo(der),'u_T_hi':hi(der),'F2_lower_bound':lo(F),'F2_upper_bound':hi(F),'failure_reason':''}
def recs():
 ev=pd.read_csv(EVENTS).set_index('event_id_historical');bw=pd.read_csv(BARR);o=[]
 for _,r in bw.iterrows():
  eid=int(r.event_id_historical);e=ev.loc[eid]
  for s in ['left','right']:o.append({'event_id_historical':eid,'side':s,'q_exact':int(r.q_exact),'seed':float(r[f'u_{s}_T']),'lambda_lo':float(e.lambda_lo),'lambda_hi':float(e.lambda_hi)})
 return o
if __name__=='__main__':
 a=int(sys.argv[1]);b=int(sys.argv[2]);rr=recs()[a:b]
 with mp_proc.Pool(min(12,max(2,os.cpu_count() or 2))) as p:o=list(p.imap_unordered(cert,rr,chunksize=1))
 fn=ROOT+f'/data/barrier_v2_{a:03d}_{b:03d}.csv';pd.DataFrame(o).to_csv(fn,index=False);print(fn,sum(x['certified'] for x in o),'/',len(o));fails=[x for x in o if not x['certified']];print(fails[:5])
