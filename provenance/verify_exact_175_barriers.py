import pandas as pd, numpy as np, math
from scipy.optimize import root_scalar
# import formulas only
src=open('/mnt/data/polish_level4_root2d.py').read().split('D=json.load')[0]
exec(src)
exact=pd.read_csv('/mnt/data/kazamibeau_level4_exact_event_census_175.csv')
base=pd.read_csv('/mnt/data/Kazamibeau_Field_Prime_Phase_DNA_SOLID_RECORD/data/kazamibeau_event_time_u_wall_barrier.csv')
# historical event IDs are 1-based; event148 removed
base['event_id_historical']=np.arange(1,len(base)+1)
base=base[base.event_id_historical!=148].copy()
rows=[]
for _,r in exact.iterrows():
    eid=int(r.event_id_historical); q=int(r.q_exact); lam=float(r.lambda_exact); Tc=float(r.T_exact)
    br=base.loc[base.event_id_historical==eid].iloc[0]
    out={'event_id_historical':eid,'transition':r.transition,'q_exact':q,'lambda_exact':lam,'T_exact':Tc}
    for side,seed in [('left',float(br.u_left_crit)),('right',float(br.u_right_crit))]:
        def f(t): return eval_all(float(t),lam,q)[3]
        def fp(t): return eval_all(float(t),lam,q)[4]
        try:
            sol=root_scalar(f,x0=seed,fprime=fp,method='newton',xtol=1e-12,maxiter=50)
            t=float(sol.root)
            # safeguard: seed should converge to local expected root; if drift > .1, bracket around seed
            if (not sol.converged) or abs(t-seed)>0.15 or abs(f(t))>1e-8:
                raise RuntimeError('newton drift')
        except Exception:
            # local bracketing expansion
            t=None
            for rad in np.linspace(.002,.2,100):
                a=seed-rad;b=seed+rad
                if f(a)*f(b)<=0:
                    rr=root_scalar(f,bracket=[a,b],method='brentq',xtol=1e-12);t=float(rr.root);break
            if t is None: raise RuntimeError((eid,side,seed))
        F2=eval_all(t,lam,q)[0]
        out[f'u_{side}_T']=t;out[f'u_{side}_residual']=f(t);out[f'F2_at_u_{side}']=F2;out[f'{side}_distance_from_event']=abs(Tc-t)
    out['barrier_min']=min(out['F2_at_u_left'],out['F2_at_u_right'])
    rows.append(out)
df=pd.DataFrame(rows)
df.to_csv('/mnt/data/kazamibeau_event_time_u_wall_barrier_exact_175.csv',index=False)
print('rows',len(df),'min barrier',df.barrier_min.min(),'all pos',bool((df[['F2_at_u_left','F2_at_u_right']].to_numpy()>0).all()))
print('max u residual',np.abs(df[['u_left_residual','u_right_residual']].to_numpy()).max())
print('worst',df.nsmallest(10,'barrier_min')[['event_id_historical','q_exact','T_exact','barrier_min','F2_at_u_left','F2_at_u_right']].to_string(index=False))
