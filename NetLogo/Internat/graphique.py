from verifier import lire, Path
import matplotlib.pyplot as plt
import numpy as np

series = lire('comparaison',120)
fig,axes=plt.subplots(1,2,figsize=(12,5),layout='constrained')
fig.suptitle("Internat   /   20 simulations par scénario",fontsize=17,weight='bold')
for ax,key,title in zip(axes,['pic','deficit'],['Maximum simultané d’infectieux','Déficit cumulé en élèves-jours']):
    for i,(nom,label) in enumerate(zip(['Reference','Vaccination','Masques','Isolement','Combinaison','Lits limites'],['Référence','Vaccination','Masques','Isolement','Combinaison','5 lits'])):
        x=np.array([int(s[-1][key]) for s in series if s[-1]['scenario']==nom])
        ax.scatter(x,5-i+np.linspace(-.19,.19,len(x)),s=21,color='#00867f',alpha=.5)
        ax.scatter(x.mean(),5-i,color='#aa3816',marker='D',s=49)
        ax.text(1.02,5-i,f'{x.mean():.2f}'.replace('.',','),transform=ax.get_yaxis_transform(),va='center')
    ax.set_yticks(range(6),['5 lits','Combinaison','Isolement','Masques','Vaccination','Référence'])
    ax.set_title(title,pad=14)
    ax.grid(axis='x',alpha=.18)
    ax.spines[['top','right','left']].set_visible(False)
    ax.set_xlabel("Points verts = essais     •     Losange = moyenne")
fig.savefig(Path(__file__).with_name('scenarios.png'),dpi=155,bbox_inches='tight')
