from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("data.csv"))
data = df[df["scenario"] == "05_AdVsRevenue"].copy()

data["Ad Spend"] = pd.to_numeric(data["study_hours"])
data["Revenue"] = pd.to_numeric(data["prep_course"])

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 5))
sns.regplot(data=data, x="Ad Spend", y="Revenue",
            marker="+", scatter_kws={"color": "darkgreen", "s": 100})
plt.title("Impact of Advertising Spend on Total Revenue")
plt.xlabel("Ad Spend ($)")
plt.ylabel("Revenue ($)")
plt.grid(True, alpha=0.4)
plt.tight_layout()
plt.show()
