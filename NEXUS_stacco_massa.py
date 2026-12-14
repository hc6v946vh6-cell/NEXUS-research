import numpy as np, pandas as pd
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
from pathlib import Path
D=Path(__file__).parent
p=pd.read_csv(D/'NEXUS_rincorsa_rovesciata_dati.csv')
q=p[p.t_s>=0].copy(); r=p[p.t_s<0].copy()
g=9.81; T=.16; dt=1/240; ts=np.linspace(-T,0,round(T*240)+1); u=(ts+T)/T
# Same absolute force targets for all masses: illustrative, not measured.
# Contact begins at crouch bottom; previous reconstructed approach supplies initial position/velocity.
xyz=['com_x_m','com_y_depth_m','com_z_m']
pos0=np.array([np.interp(-T,r.t_s,r[c]) for c in xyz]); v0=np.array([np.interp(-T,r.t_s,np.gradient(r[c],r.t_s)) for c in xyz]); v0[2]=0 # start at bottom of crouch
# six directed force channels, order +x,-x,+depth,-depth,+z,-z; force from ground only.
# vertical support starts near reference body weight, ends zero; half sine thrust/braking.
raw=np.column_stack([np.zeros_like(u), 800*np.sin(np.pi*u),np.zeros_like(u),75*np.sin(np.pi*u),790*(1-u)+2500*np.sin(np.pi*u),np.zeros_like(u)])
# Keep directional memory during the contact. Envelope forces to zero at toe-off.
ch=np.zeros_like(raw);ch[0]=raw[0]
for i in range(1,len(ts)):
    tau=np.where(raw[i]>ch[i-1],.012,.020)
    ch[i]=ch[i-1]+(raw[i]-ch[i-1])*(1-np.exp(-(ts[i]-ts[i-1])/tau))
ch*=np.minimum(1,(1-u)/.10)[:,None]
force=ch[:,::2]-ch[:,1::2]
# previous limb geometry: relative heights as a function of time, held at final pose if flight lasts longer.
def offset(t,col): return np.interp(t,q.t_s,q[col]-q.com_z_m)
def run(m,label,force_scale=1):
    F=force*force_scale; acc=F/m;acc[:,2]-=g
    v=v0+cumulative_trapezoid(acc,ts,axis=0,initial=0);pos=pos0+cumulative_trapezoid(v,ts,axis=0,initial=0)
    P,V=pos[-1],v[-1]
    def h(t):return P[2]+V[2]*t-.5*g*t*t
    def clearance(t):return h(t)+offset(t,'min_clearance_m')
    # ignore first 80ms (take-off pose reconstructed from old model, not ground constrained)
    sample=np.arange(.08,1.005,.001); landing=np.nan
    for a,b in zip(sample[:-1],sample[1:]):
        if clearance(a)>0 and clearance(b)<=0:landing=brentq(clearance,a,b);break
    flight=np.unique(np.r_[np.arange(0,landing,dt),landing]); fpos=P+flight[:,None]*V;fpos[:,2]-=.5*g*flight**2
    foot=fpos[:,2]+offset(flight,'right_foot_tip_z_m'); hand=fpos[:,2]+offset(flight,'left_hand_z_m')
    stance=pd.DataFrame({'t_s':ts,'phase':'spinta','com_x_m':pos[:,0],'com_y_depth_m':pos[:,1],'com_z_m':pos[:,2],'vx_m_s':v[:,0],'vy_depth_m_s':v[:,1],'vz_m_s':v[:,2],'Fx_N':F[:,0],'Fy_N':F[:,1],'Fz_N':F[:,2]})
    airborne=pd.DataFrame({'t_s':flight,'phase':'volo','com_x_m':fpos[:,0],'com_y_depth_m':fpos[:,1],'com_z_m':fpos[:,2],'vx_m_s':V[0],'vy_depth_m_s':V[1],'vz_m_s':V[2]-g*flight,'Fx_N':0,'Fy_N':0,'Fz_N':0,'right_foot_tip_z_m':foot,'left_hand_z_m':hand,'min_clearance_m':clearance(flight)})
    approach=r[r.t_s< -T][['t_s','phase']+xyz].copy(); data=pd.concat([approach,stance.iloc[:-1],airborne],ignore_index=True); data.insert(0,'scenario',label);data.insert(1,'mass_kg',m)
    out=dict(scenario=label,massa_kg=m,force_scale=force_scale,forza_picco_N=max(F[:,2]),impulso_verticale_netto_Ns=m*(V[2]-v0[2]),vel_verticale_stacco_m_s=V[2],vel_orizzontale_stacco_m_s=np.linalg.norm(V[:2]),altezza_stacco_m=P[2],altezza_max_com_m=P[2]+max(V[2],0)**2/(2*g),tempo_volo_s=landing,piede_al_tiro_m=h(.325)+offset(.325,'right_foot_tip_z_m'),piede_max_m=max(foot),clearance_stacco_m=clearance(0))
    return out,data
cases=[(79,'solo corpo',1),(79.95,'divisa asciutta',1),(80.10,'pioggia leggera',1),(80.25,'pioggia centrale',1),(80.55,'pioggia intensa',1),(80.25,'forza -10%',.9),(80.25,'forza +10%',1.1)]
results=[];data=[]
for m,l,s in cases:
    a,b=run(m,l,s);results.append(a);data.append(b)
summary=pd.DataFrame(results);summary.to_csv(D/'NEXUS_stacco_scenari.csv',index=False);pd.concat(data).to_csv(D/'NEXUS_stacco_traiettorie.csv',index=False)
print('pos0',pos0,'v0',v0);print(summary.round(4).to_string(index=False))
