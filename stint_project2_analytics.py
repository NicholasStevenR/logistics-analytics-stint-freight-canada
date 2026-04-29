"""
stint_project2_analytics.py -- Trade Compliance & Documentation
Employer: Stint Freight Canada | Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
Note: compliance_baseline=92.5%, exception_baseline=8.5%
"""
import numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
SEED=1577;BASE_C=92.5;BASE_E=8.5
# BASE_C=92.5%: compliance baseline | BASE_E=8.5%: documentation exception baseline
LGREY="#F5F5F5";NAVY="#1B3A5C";TEAL="#00897B";RED="#C62828";SLATE="#546E7A"
rng=np.random.default_rng(SEED);months=np.arange(1,25)
comp=BASE_C+rng.normal(0,0.5,24);comp=np.clip(comp,BASE_C-1.8,BASE_C+1.2)
err=BASE_E+rng.normal(0,0.7,24);err=np.clip(err,BASE_E-2.0,BASE_E+2.5)
fig,ax1=plt.subplots(figsize=(11.5,4),facecolor=LGREY);ax1.set_facecolor(LGREY)
ax1.plot(months,comp,color=TEAL,lw=2.2,marker="o",ms=4,label="Compliance Rate (%)")
ax2=ax1.twinx();ax2.bar(months,err,color=RED,alpha=0.5,label="Exception Rate (%)")
ax1.set_xlabel("Month");ax1.set_ylabel("Compliance Rate (%)",color=TEAL);ax2.set_ylabel("Exception Rate (%)",color=RED)
ax1.set_ylim(BASE_C-3,BASE_C+3);ax2.set_ylim(0,BASE_E+6)
ax1.set_xticks(months);ax1.tick_params(axis="x",labelsize=7)
fig.legend(loc="upper left",bbox_to_anchor=(0.07,0.93),fontsize=8,framealpha=0.85)
ax1.set_title("Trade Compliance & Documentation Exception Rate -- 24 Months",color=NAVY,fontsize=12,fontweight="bold")
fig.savefig("stint_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY);plt.close(fig)
print(f"Compliance peak: {np.max(comp):.2f}% | Exception min: {np.min(err):.2f}%")
