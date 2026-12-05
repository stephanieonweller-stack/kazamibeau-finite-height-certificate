import pandas as pd, math, os, json, multiprocessing as mp_proc
from sympy import primerange
import mpmath as mp

from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CSV=str(ROOT/'data/kazamibeau_level4_exact_event_census_175.csv')
OUT=str(ROOT/'data/kazamibeau_level4_interval_certificates_175.csv')
SUMMARY=str(ROOT/'data/kazamibeau_level4_interval_certificates_175_summary.json')
PRIMES=list(primerange(2,100001))
CSTR='1.75'

# helpers for interval endpoints
def lo(x): return float(x.a)
def hi(x): return float(x.b)
def contains0(x): return lo(x) <= 0.0 <= hi(x)
def ivabs_lower(x):
    a,b=lo(x),hi(x)
    if a<=0<=b:return 0.0
    return min(abs(a),abs(b))

def base_eval(T, q, need_u=True):
    # returns A,A',A'', U,U' for primes p<q; A is F2 base before q
    iv=mp.iv
    c=iv.mpf(CSTR); lt=iv.log(T)
    A=iv.mpf(2); Ap=iv.mpf(0); App=iv.mpf(0); U=iv.mpf(0); Up=iv.mpf(0)
    for j,p in enumerate(PRIMES):
        if p>=q: break
        P=iv.mpf(p); L=iv.log(P)
        amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt))
        b=2*L*L/(c*c*T*lt**3)
        bp=b*(-1/T-3/(T*lt))
        C=iv.cos(T*L); S=iv.sin(T*L)
        u=amp*C
        up=amp*(b*C-L*S)
        upp=amp*((b*b+bp-L*L)*C-2*b*L*S)
        U += u; Up += up
        if j==0:
            # abs(u_2): certify cos does not cross zero on T box
            if contains0(C):
                raise RuntimeError('u2 sign ambiguous')
            s=1 if lo(C)>0 else -1
            A += L*(u if s>0 else -u)
            Ap += L*(up if s>0 else -up)
            App += L*(upp if s>0 else -upp)
        else:
            A += L*u; Ap += L*up; App += L*upp
    return A,Ap,App,U,Up

def q_eval(T,q):
    iv=mp.iv; c=iv.mpf(CSTR); P=iv.mpf(q); L=iv.log(P); lt=iv.log(T)
    amp=P**iv.mpf('-0.5')*iv.exp(-(L*L)/(c*c*lt*lt))
    b=2*L*L/(c*c*T*lt**3); bp=b*(-1/T-3/(T*lt))
    C=iv.cos(T*L); S=iv.sin(T*L)
    u=amp*C; up=amp*(b*C-L*S); upp=amp*((b*b+bp-L*L)*C-2*b*L*S)
    return L*u,L*up,L*upp,u,up

def certify(row):
    mp.iv.dps=40
    eid=int(row['event_id_historical']); q=int(row['q_exact']); t0=float(row['T_exact'])
    # adaptive radius; start generous, tighten only if inclusion fails
    radii=[1e-7,3e-8,1e-8,3e-9,1e-9,3e-10]
    last=None
    for rad in radii:
        X=mp.iv.mpf([repr(t0-rad),repr(t0+rad)])
        M=mp.iv.mpf([repr(t0),repr(t0)])
        try:
            A,Ap,App,U,Up=base_eval(X,q)
            B,Bp,Bpp,uq,uqp=q_eval(X,q)
            Eprime=A*Bpp-App*B
            if contains0(Eprime):
                last=('Eprime_zero',rad,lo(Eprime),hi(Eprime)); continue
            Am,Apm,_,_,_=base_eval(M,q)
            Bm,Bpm,_,_,_=q_eval(M,q)
            Em=Am*Bpm-Apm*Bm
            N=M-Em/Eprime
            nlo,nhi=lo(N),hi(N); xlo,xhi=lo(X),hi(X)
            if not (xlo < nlo and nhi < xhi):
                last=('newton_no_inclusion',rad,nlo,nhi,xlo,xhi); continue
            # Lambda enclosure valid for the unique T root in X
            if contains0(B):
                last=('B_zero',rad,lo(B),hi(B)); continue
            Lam=-A/B
            # exact fold properties on X x Lambda
            Fpp=App+Lam*Bpp
            u=U+Lam*uq
            # also F/F_T residual intervals at root are algebraically exact; no need evaluate dependency-heavy F
            if not (lo(Lam)>0 and hi(Lam)<1):
                last=('lambda_not_interior',rad,lo(Lam),hi(Lam)); continue
            if not hi(u)<0:
                last=('u_not_negative',rad,lo(u),hi(u)); continue
            if contains0(Fpp):
                last=('Fpp_zero',rad,lo(Fpp),hi(Fpp)); continue
            return {
                'event_id_historical':eid,'q_exact':q,'certified':True,'T_center':t0,'T_box_radius':rad,
                'T_root_lo':nlo,'T_root_hi':nhi,
                'lambda_lo':lo(Lam),'lambda_hi':hi(Lam),
                'u_lo':lo(u),'u_hi':hi(u),
                'F2_TT_lo':lo(Fpp),'F2_TT_hi':hi(Fpp),
                'Eprime_lo':lo(Eprime),'Eprime_hi':hi(Eprime),
                'proof':'interval Newton on eliminant E=A B\' - A\' B; lambda=-A/B',
                'failure_reason':''
            }
        except Exception as e:
            last=('exception',rad,repr(e))
    return {'event_id_historical':eid,'q_exact':q,'certified':False,'T_center':t0,'failure_reason':repr(last)}

def main():
    df=pd.read_csv(CSV)
    records=df.to_dict('records')
    workers=min(12, max(2, os.cpu_count() or 2))
    with mp_proc.Pool(workers) as pool:
        out=list(pool.imap_unordered(certify,records,chunksize=1))
    odf=pd.DataFrame(out).sort_values('event_id_historical')
    odf.to_csv(OUT,index=False)
    cert=odf[odf.certified==True]
    summary={
      'method':'Interval Newton certification of one-dimensional eliminant E(T)=A(T)B\'(T)-A\'(T)B(T), with lambda=-A/B. Interval arithmetic: mpmath.iv, 40 decimal digits.',
      'n_total':int(len(odf)),'n_certified':int(len(cert)),'n_failed':int((~odf.certified).sum()),
      'failed_event_ids':[int(x) for x in odf.loc[~odf.certified,'event_id_historical'].tolist()],
      'max_T_root_box_width':float((cert.T_root_hi-cert.T_root_lo).max()) if len(cert) else None,
      'min_lambda_lower':float(cert.lambda_lo.min()) if len(cert) else None,
      'max_lambda_upper':float(cert.lambda_hi.max()) if len(cert) else None,
      'max_u_upper':float(cert.u_hi.max()) if len(cert) else None,
      'min_abs_F2_TT_lower':float(min(cert.apply(lambda r: min(abs(r.F2_TT_lo),abs(r.F2_TT_hi)) if not (r.F2_TT_lo<=0<=r.F2_TT_hi) else 0,axis=1))) if len(cert) else None,
      'status':'CERTIFIED' if len(cert)==len(odf) else 'PARTIAL'
    }
    with open(SUMMARY,'w') as f: json.dump(summary,f,indent=2)
    print(json.dumps(summary,indent=2))
    if len(cert)!=len(odf): print(odf[~odf.certified][['event_id_historical','failure_reason']].to_string(index=False))

if __name__=='__main__': main()
