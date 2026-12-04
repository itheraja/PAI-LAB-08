from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("data.csv"))
data = df[df["scenario"] == "03_SalaryDiff"].copy()
data["exam_score"] = pd.to_numeric(data["exam_score"])

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 5))
sns.boxplot(data=data, x="prep_course", y="exam_score",
            order=["Entry", "Mid", "Senior"], hue="prep_course",
            hue_order=["Entry", "Mid", "Senior"], palette="Set2",
            legend=False)
plt.title("Salary Spread Across Experience Levels")
plt.xlabel("Experience Level")
plt.ylabel("Salary ($)")
plt.tight_layout()
plt.show()
