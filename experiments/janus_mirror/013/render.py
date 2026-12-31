"""Build the offline time slider and optionally render a separate summary chart."""
import base64
from pathlib import Path
import sys
from walls import evolve,np
from kick import half_turn

here=Path(__file__).resolve().parent
r,H=evolve(2000,.14,kick=True)
phi=H[:,0]/(2*np.pi)
region=slice(200,1301,8)
profiles=phi[:,:,region]
assert profiles.min()>-.5 and profiles.max()<1.3
raw=np.rint(100*profiles+60).astype('uint8')
code=base64.b64encode(raw.tobytes()).decode()
template=(here/'lab.template').read_text()
(here/'Janus-013.html').write_text(template.replace('BASE64',code))

if '--chart' in sys.argv:
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    c='#ecf5f9'
    fig=plt.figure(figsize=(9,8),facecolor='#071924')
    fig.text(.09,.945,'JANUS    /    013       •       SIMULATED FIELD',color='#66ddc4',fontsize=11,weight='bold')
    fig.text(.09,.88,'Two fronts separate as both fall inward',color=c,fontsize=20,weight='bold')
    fig.text(.09,.835,'The horizon stays at radius 1. Read from top to bottom as time passes.',color=c,fontsize=12)
    ax=fig.add_axes([.11,.245,.83,.53])
    cm=LinearSegmentedColormap.from_list('q',['#c87eae','#102938','#206078','#3aa2ab','#87ecd1'],N=256)
    ax.imshow(phi[:,0],aspect='auto',extent=[r[0]-.00025,r[-1]+.00025,.141,-.001],
              interpolation='bilinear',cmap=cm,vmin=-.35,vmax=1.05)
    roots=np.array([half_turn(r,q*2*np.pi) for q in phi[5:,0]])
    ax.plot(roots,np.arange(5,71)*.002,color='white',lw=1.8)
    ax.axvline(1,color='#ffc16b',ls='--',lw=2)
    ax.text(.973,.10,'Horizon',rotation=90,color='#ffd294',fontsize=12)
    ax.text(.697,.121,'≈ 2π',color='#082636',fontsize=14,ha='center',weight='bold')
    ax.text(.885,.022,'Pulse starts\nat 0.85',color='white',fontsize=11,ha='center')
    ax.set(xlim=(.5,1.06),ylim=(.14,0))
    ax.tick_params(colors=c,labelsize=11)
    ax.set_xlabel('Radius in horizon units',color=c,fontsize=12,labelpad=7)
    ax.set_ylabel('Time in horizon light-crossing units',color=c,fontsize=11)
    for s in ax.spines.values():s.set_visible(False)
    fig.text(.09,.107,'White lines mark the two crossings of π. The light region approaches 2π.',color=c,fontsize=12)
    fig.text(.09,.058,'Fixed Schwarzschild geometry  •  Spherical sine-Gordon test field  •  2,000 intervals per horizon radius',color='#abbdcb',fontsize=10)
    fig.savefig(sys.argv[sys.argv.index('--chart')+1],dpi=145)
