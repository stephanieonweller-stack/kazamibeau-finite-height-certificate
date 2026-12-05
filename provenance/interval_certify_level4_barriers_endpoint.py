import pandas as pd, math, os, json, multiprocessing as mp_proc, sys
import mpmath as mp
from sympy import primerange
from pathlib import Path
ROOTP=Path(__file__).resolve().parents[1]; ROOT=str(ROOTP); EVENTS=str(ROOTP/'data/kazamibeau_level4_interval_certificates_175.csv'); BARR=str(ROOTP/'data/kazamibeau_event_time_u_wall_barrier_exact_175.csv')
PRIMES=list(primerange(2,100001)); CSTR='1.75'
def lo(x): return float(x.a)
def hi(x): return float(x.b)
def contains0(x): return lo(x)<=0<=hi(x)
def down(x): return math.nextafter(float(x),-math.inf)
def up(x): return math.nextafter(float(x),math.inf)

def base_u(T,q,der=False):
 iv=mp.iv;c=iv.mpf(CSTR);lt=iv.log(T);U=iv.mpf(0);Up=iv.mpf(0)
 for p in PRIMES:
  if p>=q:break
  P=iv.mpf(p);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));b=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L)
  U+=amp*C
  if der:Up+=amp*(b*C-L*S)
 return (U,Up) if der else U

def q_u(T,q,der=False):
 iv=mp.iv;c=iv.mpf(CSTR);P=iv.mpf(q);L=iv.log(P);lt=iv.log(T);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));b=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L);u=amp*C
 return (u,amp*(b*C-L*S)) if der else u

def full_box(T,q):
 iv=mp.iv;c=iv.mpf(CSTR);lt=iv.log(T);A=iv.mpf(2);U=iv.mpf(0);Up=iv.mpf(0)
 for j,p in enumerate(PRIMES):
  if p>=q:break
  P=iv.mpf(p);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));b=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L);u=amp*C;ud=amp*(b*C-L*S);U+=u;Up+=ud
  if j==0:
   if contains0(C):raise RuntimeError('u2 sign ambiguous')
   A+=L*(u if lo(C)>0 else -u)
  else:A+=L*u
 P=iv.mpf(q);L=iv.log(P);amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt));b=2*L*L/(c*c*T*lt**3);C=iv.cos(T*L);S=iv.sin(T*L);uq=amp*C;uqd=amp*(b*C-L*S)
 return A,U,Up,L*uq,uq,uqd

def certify(rec):
 mp.iv.dps=35; eid=int(rec['event_id_historical']);side=rec['side'];q=int(rec['q_exact']);seed=float(rec['seed']);Lam=mp.iv.mpf([repr(down(rec['lambda_lo'])),repr(up(rec['lambda_hi']))])
 for rad in [3e-5,1e-4,3e-4,1e-3,3e-3,1e-2]:
  a=mp.iv.mpf([repr(seed-rad),repr(seed-rad)]);b=mp.iv.mpf([repr(seed+rad),repr(seed+rad)]);Y=mp.iv.mpf([repr(seed-rad),repr(seed+rad)])
  Ua=base_u(a,q)+Lam*q_u(a,q);Ub=base_u(b,q)+Lam*q_u(b,q)
  if not ((hi(Ua)<0 and lo(Ub)>0) or (hi(Ub)<0 and lo(Ua)>0)):continue
  A,U,Up,B,uq,uqd=full_box(Y,q);ud=Up+Lam*uqd;F=A+Lam*B
  if contains0(ud) or lo(F)<=0:continue
  return {'event_id_historical':eid,'side':side,'q_exact':q,'certified':True,'wall_seed':seed,'T_bracket_radius':rad,'T_bracket_lo':seed-rad,'T_bracket_hi':seed+rad,'lambda_lo_used':down(rec['lambda_lo']),'lambda_hi_used':up(rec['lambda_hi']),'u_endpoint_a_lo':lo(Ua),'u_endpoint_a_hi':hi(Ua),'u_endpoint_b_lo':lo(Ub),'u_endpoint_b_hi':hi(Ub),'u_T_lo':lo(ud),'u_T_hi':hi(ud),'F2_lower_bound':lo(F),'F2_upper_bound':hi(F),'failure_reason':''}
 return {'event_id_historical':eid,'side':side,'q_exact':q,'certified':False,'wall_seed':seed,'failure_reason':'no certifying radius'}

def allrecs():
 ev=pd.read_csv(EVENTS).set_index('event_id_historical');bw=pd.read_csv(BARR);rr=[]
 for _,r in bw.iterrows():
  eid=int(r.event_id_historical);er=ev.loc[eid]
  for side in ['left','right']:rr.append({'event_id_historical':eid,'side':side,'q_exact':int(r.q_exact),'seed':float(r[f'u_{side}_T']),'lambda_lo':float(er.lambda_lo),'lambda_hi':float(er.lambda_hi)})
 return rr
if __name__=='__main__':
 start=int(sys.argv[1]);end=int(sys.argv[2]);recs=allrecs()[start:end];workers=min(16,max(2,os.cpu_count() or 2))
 with mp_proc.Pool(workers) as pool:out=list(pool.imap_unordered(certify,recs,chunksize=1))
 fn=ROOT+f'/data/barrier_cert_batch_{start:03d}_{end:03d}.csv';pd.DataFrame(out).to_csv(fn,index=False);print(fn,'cert',sum(x['certified'] for x in out),'/',len(out))
