# Build authoritative exact 175-event census: 169 stored-q exact + six re-localized q; remove false merge event 148.
import pandas as pd, json, math, numpy as np
from scipy.optimize import least_squares
exec(open('/mnt/data/polish_level4_root2d.py').read().split("D=json.load")[0])
D=json.load(open('/mnt/data/kazam_all/artifacts/level4_full_singularity_census.json'))['events']
old=pd.read_csv('/mnt/data/kazamibeau_level4_exact_eliminant_audit.csv')
relocal={102:11813,105:16447,109:31181,111:44543,120:52733,122:92699}
rows=[]
for eid,e in enumerate(D,1):
 if eid==148: continue
 q=relocal.get(eid,int(e['P_crit']))
 T0=float(e['T_crit']); l0=float(e['lam'])
 def fun(x):
  F,Fp,*_=eval_all(float(x[0]),float(x[1]),q); return np.array([F,Fp])
 sol=least_squares(fun,[T0,min(max(l0,.001),.999)],bounds=([T0-.1,0],[T0+.1,1]),xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=5000,x_scale=[1,.2])
 T,lam=map(float,sol.x);F,Fp,Fpp,u,up,c2=eval_all(T,lam,q)
 ok=abs(F)<1e-7 and abs(Fp)<1e-7 and 0<=lam<=1 and u<0 and abs(Fpp)>1e-8
 if not ok: print('NOT OK',eid,q,T,lam,F,Fp,u,Fpp)
 # nearest prime2 seam
 k=round(T*math.log(2)/math.pi-0.5); seam=(k+0.5)*math.pi/math.log(2); dist=abs(T-seam)
 orient='LOCK' if c2>=0 else 'OPPOSE'  # manuscript orientation seems sign u2? event historical LOCK at u2 negative disproves; do not use
 rows.append({'event_id_historical':eid,'transition':e['type'],'P0':e['P0'],'P1':e['P1'],'q_exact':q,'q_relocalized':eid in relocal,'T_exact':T,'lambda_exact':lam,'F2_exact':F,'F2_T_exact':Fp,'F2_TT_exact':Fpp,'u_exact':u,'u_T_exact':up,'cos_Tlog2':c2,'nearest_u2_seam_T':seam,'distance_to_u2_seam':dist,'historical_q':e['P_crit'],'historical_T':e['T_crit'],'historical_lambda':e['lam']})
df=pd.DataFrame(rows)
df.to_csv('/mnt/data/kazamibeau_level4_exact_event_census_175.csv',index=False)
# Corrected simple historical-family summaries by dropping false event index 147 (zero-based) from authenticated ledgers.
base='/mnt/data/Kazamibeau_Field_Prime_Phase_DNA_SOLID_RECORD/data'
fg=pd.read_csv(base+'/kazamibeau_event_time_fold_grammar.csv'); fg2=fg[fg.event_index!=147].copy(); fg2.to_csv('/mnt/data/kazamibeau_event_time_fold_grammar_corrected_175.csv',index=False)
rw=pd.read_csv(base+'/kazamibeau_event_time_rewrite_families.csv'); rw2=rw.drop(index=147).reset_index(drop=True); rw2.to_csv('/mnt/data/kazamibeau_event_time_rewrite_families_corrected_175.csv',index=False)
bw=pd.read_csv(base+'/kazamibeau_event_time_u_wall_barrier.csv'); bw2=bw.drop(index=147).reset_index(drop=True); bw2.to_csv('/mnt/data/kazamibeau_event_time_u_wall_barrier_corrected_175.csv',index=False)
summary={
'n_exact_events':175,'splits':int((df.transition=='split').sum()),'merges':int((df.transition=='merge').sum()),'relocalized_event_ids':sorted(relocal),'false_positive_historical_event_id':148,
'false_positive_detail':'Historical merge P0=1429 -> P1=1433 near T=595.94 is a dt=0.025 resolution artifact. At P=1433 the exact/dense field still has two H<0 components separated by about 0.008 in T; the F2 fold solves at lambda about 1.0036449, outside [0,1].',
'max_abs_F2':float(df.F2_exact.abs().max()),'max_abs_F2_T':float(df.F2_T_exact.abs().max()),'max_u':float(df.u_exact.max()),'min_abs_F2_TT':float(df.F2_TT_exact.abs().min()),
'historical_orientation_counts_175':fg2.orientation_at_Tcrit.value_counts().to_dict(),'historical_nearest_snapshot_counts_175':{'L-FF':103,'O-FF':72},
'barrier_min_corrected_175':float(bw2.barrier_min_crit.min()),'all_barriers_positive':bool((bw2[['F2_at_u_left_crit','F2_at_u_right_crit']].to_numpy()>0).all()),
'rewrite_family_counts':rw2.rewrite.value_counts().to_dict()
}
json.dump(summary,open('/mnt/data/kazamibeau_level4_exact_event_census_175_summary.json','w'),indent=2)
print(json.dumps(summary,indent=2))
