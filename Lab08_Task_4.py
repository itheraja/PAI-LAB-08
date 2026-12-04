from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("data.csv"))
data = df[df["scenario"] == "04_CustAgeDist"].copy()

data["Age"] = pd.to_numeric(data["prep_course"])
data["Gender"] = data["study_hours"]

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 5))
sns.histplot(data=data, x="Age", hue="Gender", bins=5, kde=True,
             multiple="layer", alpha=0.5)
plt.title("Customer Age Distribution by Gender")
plt.xlabel("Age")
plt.ylabel("Customer Count")
plt.tight_layout()
plt.show()
