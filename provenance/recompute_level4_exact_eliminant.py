import json, math, numpy as np, pandas as pd
from scipy.optimize import least_squares, root
from sympy import primerange
c=1.75
primes=np.array(list(primerange(2,100001)),dtype=int)

def terms(T,ps,second=False):
 ps=np.asarray(ps,float); L=np.log(ps); lt=np.log(T)
 A=ps**-0.5*np.exp(-(L*L)/(c*c*lt*lt)); b=2*L*L/(c*c*T*lt**3); bp=b*(-1/T-3/(T*lt))
 C=np.cos(T*L); S=np.sin(T*L); u=A*C; up=A*(b*C-L*S)
 if not second:return u,up
 upp=A*((b*b+bp-L*L)*C-2*b*L*S); return u,up,upp

def eval_all(T,lam,q):
 ps=primes[primes<q]; u,up,upp=terms(T,ps,True); l=np.log(ps.astype(float)); s=1 if u[0]>=0 else -1
 F=2+l[0]*abs(u[0])+np.dot(l[1:],u[1:]); Fp=l[0]*s*up[0]+np.dot(l[1:],up[1:]); Fpp=l[0]*s*upp[0]+np.dot(l[1:],upp[1:]); ub=u.sum(); ubp=up.sum()
 uq,uqp,uqpp=terms(T,[q],True); L=math.log(q); uq,uqp,uqpp=uq[0],uqp[0],uqpp[0]
 return F+lam*L*uq,Fp+lam*L*uqp,Fpp+lam*L*uqpp,ub+lam*uq,ubp+lam*uqp,math.cos(T*math.log(2))

D=json.load(open('/mnt/data/kazam_all/artifacts/level4_full_singularity_census.json'))
rows=[]
for i,e in enumerate(D['events'],1):
 q=int(e['P_crit']); T0=float(e['T_crit']); l0=float(e['lam'])
 def fun(x):
  F,Fp,*_=eval_all(float(x[0]),float(x[1]),q); return np.array([F,Fp])
 loT=min(float(e['L']),T0)-.5; hiT=max(float(e['R']),T0)+.5
 sol=least_squares(fun,[T0,l0],bounds=([loT,0],[hiT,1]),xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=5000,x_scale=[1,.2])
 T,lam=map(float,sol.x); F,Fp,Fpp,u,up,c2=eval_all(T,lam,q)
 exact=(abs(F)<1e-7 and abs(Fp)<1e-7 and u<0 and abs(c2)>1e-8 and 0<=lam<=1 and abs(Fpp)>1e-8)
 if exact:
  Tu,lu=T,lam; Fu,Fpu,Fppu,uu,upu,c2u=F,Fp,Fpp,u,up,c2
  status='EXACT_IN_PATH'
 else:
  su=root(fun,[T0,l0],method='hybr',options={'xtol':1e-11,'maxfev':5000})
  Tu,lu=map(float,su.x); Fu,Fpu,Fppu,uu,upu,c2u=eval_all(Tu,lu,q)
  status='FINITE_GRID_ONLY_AT_STORED_Q'
 rows.append({
  'event_id':i,'transition':e['type'],'P0':e['P0'],'P1':e['P1'],'q_stored':q,'T_band_L':e['L'],'T_band_R':e['R'],
  'T_recorded':T0,'lambda_recorded':l0,'F2_recorded':e['F2'],'F2_T_recorded':e['F2_T'],'u_recorded':e['u'],'m_min_recorded':e['m_min'],
  'exact_status':status,'T_polished':Tu,'lambda_polished':lu,'delta_T':Tu-T0,'delta_lambda':lu-l0,
  'F2_polished':Fu,'F2_T_polished':Fpu,'F2_TT_polished':Fppu,'u_polished':uu,'u_T_polished':upu,'cos_Tlog2_polished':c2u,
  'lambda_in_unit_interval':bool(0<=lu<=1),'u_negative':bool(uu<0),'nondegenerate_F2_fold':bool(abs(Fppu)>1e-8),
  'inside_recorded_T_band':bool(float(e['L'])-1e-9<=Tu<=float(e['R'])+1e-9)
 })
df=pd.DataFrame(rows)
out='/mnt/data/kazamibeau_level4_exact_eliminant_audit.csv'; df.to_csv(out,index=False)
exact=df[df.exact_status=='EXACT_IN_PATH']; fail=df[df.exact_status!='EXACT_IN_PATH']
summary={
 'source_artifact':'level4_full_singularity_census.json','n_total':len(df),'n_exact_in_path':len(exact),'n_finite_grid_only_at_stored_q':len(fail),
 'exact_split_count':int((exact.transition=='split').sum()),'exact_merge_count':int((exact.transition=='merge').sum()),
 'residual_event_ids':[int(x) for x in fail.event_id],
 'residual_unconstrained_lambdas':{str(int(r.event_id)):float(r.lambda_polished) for _,r in fail.iterrows()},
 'exact_max_abs_F2':float(exact.F2_polished.abs().max()),'exact_max_abs_F2_T':float(exact.F2_T_polished.abs().max()),
 'exact_max_u':float(exact.u_polished.max()),'exact_min_abs_F2_TT':float(exact.F2_TT_polished.abs().min()),
 'exact_max_abs_delta_T':float(exact.delta_T.abs().max()),'exact_median_abs_delta_T':float(exact.delta_T.abs().median()),
 'historical_max_abs_F2':float(df.F2_recorded.abs().max()),'historical_max_abs_F2_T':float(df.F2_T_recorded.abs().max()),
 'historical_u_max':float(df.u_recorded.max()),'historical_u_min':float(df.u_recorded.min()),
 'conclusion':'The 176-row finite-grid split/merge inventory remains intact. Exact one-prime eliminant verification closes 169 events at their stored q with lambda in [0,1]. Seven stored q rows do not exact-close on the one-prime path; six require negative lambda and one requires lambda > 1. These seven remain unresolved at exact-mechanism level.'
}
json.dump(summary,open('/mnt/data/kazamibeau_level4_exact_eliminant_summary.json','w'),indent=2)
print(json.dumps(summary,indent=2))
