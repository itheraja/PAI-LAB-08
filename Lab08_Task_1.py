from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("data.csv"), keep_default_na=False)
data = df[df["scenario"] == "01_StudyVsScore"].copy()
data["study_hours"] = pd.to_numeric(data["study_hours"])
data["exam_score"] = pd.to_numeric(data["exam_score"])

sns.set_theme(style="whitegrid")
plt.figure(figsize=(9, 5))
sns.scatterplot(data=data, x="study_hours", y="exam_score",
                hue="prep_course", style="prep_course", s=100)
plt.title("Study Hours vs. Exam Score by Prep Course Status")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.grid(True, alpha=0.4)
plt.tight_layout()
plt.show()
