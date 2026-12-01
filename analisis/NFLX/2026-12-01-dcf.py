# NFLX DCF encadenado (contrato 2026-12-01-tesis.md). $M
price=60.95; sh0=4211.0; netdebt=6900.0
mcap=price*sh0; print(f"mcap={mcap:.0f}")
def pvg(g,f0,r=.09,gt=.025):
    pv=0;f=f0
    for t in range(1,11): f*=1+g; pv+=f/(1+r)**t
    return pv+f*(1+gt)/(r-gt)/(1+r)**10
lo,hi=-.5,1
for _ in range(200):
    m=(lo+hi)/2
    if pvg(m,12000)>mcap: hi=m
    else: lo=m
print(f"g implícito (FCF 2026e $12.000M, antes de SBC; SBC no disponible) vs mcap = {m*100:.2f}%")
R0=51100.0; m0=0.235
sc={'Pes':(65000,75000,.20,4100,.25),'Base':(78000,105000,.26,3800,.50),'Opt':(88000,130000,.30,3600,.25)}
def run(k,r=.09,g=.025,v=False):
    y5,y10,mt,sh,p=sc[k]; a=(y5/R0)**.2; b=(y10/y5)**.2
    rev=[R0*a**t for t in range(1,6)]+[y5*b**t for t in range(1,6)]
    f=[R*(m0+(mt-m0)*min(t,5)/5) for t,R in enumerate(rev,1)]
    pv=sum(x/(1+r)**t for t,x in enumerate(f,1)); tv=rev[-1]*mt*(1+g)/(r-g); pvtv=tv/(1+r)**10
    ev=pv+pvtv; eq=ev-netdebt; val=eq/sh
    if v:
        print(f"\n{k}: VP flujos {pv:.0f}; VT {tv:.0f}; VP VT {pvtv:.0f}; EV {ev:.0f}; -deuda neta {netdebt} = Equity {eq:.0f} / {sh}M = ${val:.2f}")
        for t,(R,x) in enumerate(zip(rev,f),1): print(f"  A{t}: ventas {R:.0f} FCFF {x:.0f} VP {x/(1+r)**t:.0f}")
    return val
vals={k:run(k,v=True) for k in sc}
print(f"\nValor esperado = {sum(sc[k][4]*vals[k] for k in sc):.2f}")
print("Sensibilidad base:")
for r in (.08,.09,.10): print(r,["%.2f"%run('Base',r,g) for g in (.02,.025,.03)])
