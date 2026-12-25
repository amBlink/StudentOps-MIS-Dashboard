"""Optional: regenerate the README analytics chart (requires matplotlib)."""
from analysis import connect, ROOT
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

with connect() as db:
    groups = db.execute('SELECT centre,SUM(fee_paid),SUM(outstanding),100.0*SUM(classes_attended)/SUM(classes_scheduled) FROM student_metrics GROUP BY centre ORDER BY SUM(outstanding) DESC').fetchall()
names,paid,due,attend = zip(*groups)
fig, (a,b) = plt.subplots(1,2,figsize=(11,4.4),facecolor='#f3f6f7')
fig.suptitle('StudentOps | Centre performance',ha='left',x=.06,y=.98,fontsize=18,fontweight='bold',color='#172c3a')
for ax in (a,b):
    ax.set_facecolor('#ffffff')
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(axis='both',length=0,labelsize=10)
    ax.grid(axis='x',alpha=.17)
    ax.set_axisbelow(True)
a.barh(names,[x/100000 for x in paid],color='#087e78',label='Collected')
a.barh(names,[x/100000 for x in due],left=[x/100000 for x in paid],color='#e9a66a',label='Outstanding')
a.invert_yaxis()
a.set_title('Fee collection (₹ lakh)',loc='left',fontweight='bold',fontsize=12,pad=12)
a.legend(loc='lower center',bbox_to_anchor=(.5,-.27),ncol=2,frameon=False,fontsize=9)
b.barh(names,attend,color=['#e9a66a' if x<75 else '#087e78' for x in attend])
b.invert_yaxis()
b.axvline(75,color='#536b75',ls='--',lw=1)
b.set_xlim(0,100)
b.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x:.0f}%'))
b.set_title('Weighted attendance',loc='left',fontweight='bold',fontsize=12,pad=12)
for i,x in enumerate(attend): b.text(x+1,i,f'{x:.1f}%',va='center',fontsize=10,color='#172c3a')
fig.text(.06,.025,'Source: 240 synthetic student records • July–December 2026',color='#5b6e7a',fontsize=9)
fig.subplots_adjust(left=.12,right=.97,top=.81,bottom=.21,wspace=.35)
fig.savefig(ROOT/'assets/centre-performance.png',dpi=160)
