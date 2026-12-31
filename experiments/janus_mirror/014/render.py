"""Build a static offline slider and an optional high resolution figure from the solver."""
from run import *
from scipy.ndimage import gaussian_filter1d
import base64,json,sys

def chart(out,D,L,d1,d2):
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    import matplotlib.ticker as ticker
    bg='#071924'; pane='#102a3a'; ink='#e4f5f8'; mint='#61e4c8'; gold='#ffbe6d'
    fig=plt.figure(figsize=(10,9.3),facecolor=bg)
    def txt(x,y,s,size,color=ink,bold=False):
        fig.text(x,y,s,size=size,color=color,weight='bold' if bold else 'normal')
    def axes(dim):
        ax=fig.add_axes(dim,facecolor=pane)
        ax.tick_params(colors=ink,labelsize=10,length=0,pad=6)
        for s in ax.spines.values():s.set_visible(False)
        ax.set_xlim(0,.48);ax.xaxis.set_major_locator(ticker.MultipleLocator(.08))
        return ax
    txt(.09,.945,'JANUS   /   014        •        SCHWARZSCHILD SIMULATION',11,mint,True)
    txt(.09,.89,'Six cycles on the way in',26,ink,True)
    txt(.09,.852,'The falling probe crosses the horizon during cycle four. Two full cycles follow.',13)
    ax=axes([.09,.602,.86,.193])
    th=(1.2**1.5-1)*2/3
    ax.axvspan(th,.48,color='#17394b');ax.axhline(0,color='#608599',lw=1)
    ax.plot(T,trace(D),color=mint,lw=2.4)
    tc=crossings(trace(D));ax.scatter(tc[1:],np.zeros(len(tc)-1),s=27,c='white',zorder=4)
    ax.axvline(th,color=gold,ls='--')
    ax.text(th+.006,3.98,'Horizon crossing',color=gold,va='top')
    ax.set_ylim(-4.5,4.5); ax.set_yticks([-4,-2,0,2,4]);ax.set_ylabel('Field (radians)',color=ink)
    txt(.09,.536,'White dots mark returns through zero from below. The field stays concentrated near the probe.',11)
    txt(.09,.47,'Two shells, different starting phases',19,ink,True)
    txt(.09,.429,'In step   /   final gap 0.088',12,mint,True)
    txt(.55,.429,'Opposed   /   final gap 0.204',12,mint,True)
    cm=LinearSegmentedColormap.from_list('ramp',[pane,'#14566b','#23acb1','#73efce','#fff5c4'])
    den=[gaussian_filter1d(density(d),6,axis=1) for d in [d1,d2]]
    vmax=max(v.max() for v in den)
    for j,e in enumerate(den):
        ax=axes([.09+.46*j,.158,.4,.245])
        ax.imshow(e.T,origin='lower',aspect='auto',extent=[-.001,.481,R[0]-.001,R[-1]+.001],
                  cmap=cm,vmin=0,vmax=vmax)
        ax.set_ylim(.48,1.36);ax.set_yticks([.6,.8,1,1.2]);ax.set_xticks([0,.12,.24,.36,.48])
        ax.axhline(1,color=gold,lw=1.4,ls='--')
        if j==0:ax.set_ylabel('Radius',color=ink)
        ax.set_xlabel('Time',color=ink)
    txt(.09,.073,'Brighter bands show more energy per radial interval. Dashed lines mark the horizon.',11)
    txt(.09,.036,'Units of 2GM/c² and 2GM/c³   •   Fixed geometry   •   Scalar test field   •   No telescope data',10,'#afc8d6')
    fig.savefig(out,dpi=150)

def render(exe,out=None):
    D=solve(exe,seeds=((1.2,.94,1),))[0]
    L=solve(exe,linear=True,seeds=((1.2,.94,1),))[0]
    pairs=[solve(exe,seeds=((1.14,.94,1),(1.26,.94,s)))[0] for s in (1,-1)]
    single=[trace(D),trace(L)]
    curves=[gaussian_filter1d(density(d),6,axis=1)[::4,45:566:4] for d in pairs]
    raw=np.rint(255*np.array(curves)/np.max(curves)).astype('uint8')
    assert raw.shape==(2,61,131)
    assert all(abs(q).max()<5 for q in single)
    code=(ROOT/'lab.template').read_text().replace('BANDS',base64.b64encode(raw.tobytes()).decode())
    code=code.replace('SIGNALS',json.dumps([v.round(5).tolist() for v in single]))
    Path('Janus-014.html').write_text(code)
    if out: chart(out,D,L,*pairs)

if __name__=='__main__':
    with TemporaryDirectory() as td:
        render(build(td),sys.argv[1] if len(sys.argv)>1 else None)
