"""Render the two report figures from a summary file."""
import csv,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
with (out/'summary.csv').open() as f:
    data={(r['kind'],int(r['n']),int(r['m']),r['method']):float(r['ms']) for r in csv.DictReader(f)}
for figid in (1,2):
    fig,axes=plt.subplots(1,2,figsize=(9,3.9),layout='constrained')
    for ax,kind in zip(axes,('R26','Fail')):
        x=[8,32,128] if figid==1 else [1000,10000,100000]
        for method,color,mark in zip(['Naive','KMP','RK'],['#c25127','#00766e','#3954a1'],'os^'):
            y=[data[kind,100000,i,method] if figid==1 else data[kind,i,128,method] for i in x]
            ax.plot(range(3),y,color=color,marker=mark,label=method,lw=2.4,ms=7)
        ax.set_xticks(range(3),[f'{i:,}' for i in x])
        ax.set_xlabel('Pattern length (m)' if figid==1 else 'Text length (n)')
        ax.set_title({'R26':'Random (26 letters)','Fail':'Repeated A, no match'}[kind],loc='left',weight='bold')
        if figid==2 or kind=='Fail':
            ax.set_yscale('log')
            ax.set_ylabel('Time (ms, log scale)')
        else:
            ax.set_ylim(bottom=0,top=ax.dataLim.ymax*1.45)
            ax.set_ylabel('Time (ms)')
        ax.grid(axis='y',alpha=.25)
        ax.margins(x=.1,y=.23)
        ax.spines[['top','right']].set_visible(False)
        ax.legend(ncol=3,fontsize=8,frameon=False,loc='upper left' if figid==1 else 'lower right')
    fig.savefig(out/f'figure{figid}.png',dpi=190)
