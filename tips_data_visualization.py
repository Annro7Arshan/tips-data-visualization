import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df=sns.load_dataset("tips")

sns.set_theme(style="whitegrid", palette="Set2")
#Create a 2x2 dashboard 
fig,axes=plt.subplots(2,2, figsize=(16,12))
fig.suptitle('Restaurant Tips Dashboard', fontsize=18, fontweight='bold',y=0.98)

#Title states the finding , not just the variables
sns.histplot(data=df, x="total_bill",bins=20,ax=axes[0,0],color="#66c2a5")
axes[0,0].set_title("Most Bills Are under $25",fontsize=14,fontweight='bold')
axes[0,0].set_xlabel("Total Bill (USD)")
axes[0,0].set_ylabel("Number of Meals")

#Boxplot (Compare Groups)
sns.boxplot(data=df, x="day", y="tip", ax=axes[0,1])
axes[0,1].set_title("Tips are slightly Higher on Weekends", fontsize=14, fontweight="bold")
axes[0,1].set_xlabel("Day of the week")
axes[0,1].set_ylabel("Tip (USD)")

#Scatterplot (Two Numbers)
sns.scatterplot(data=df,x="total_bill",y="tip",hue="time",ax=axes[0,1],alpha=0.8)
axes[0,1].set_title("Largerr Bills Result in Larger Tips",fontsize=14, fontweight="bold")
axes[0,1].set_xlabel("Total Bill (USD)")
axes[0,1].set_ylabel("Tip (USD)")
axes[0,1].legend(title="Time")

#Correlation heatmap
#Compute correleation only with numeric columns

corr_matrix=df.select_dtypes("number").corr()
sns.heatmap(corr_matrix,annot=True,cmap="Blues",ax=axes[1,1],fmt=".2f")
axes[1,1].set_title("Total Bill and Tip are Strongly Correlated", fontsize=14,fontweight="bold")

plt.subplots_adjust(hspace=0.4,wspace=0.3)
plt.savefig("tips_dashboard.png",dpi=150,bbox_inches='tight')
plt.show()
