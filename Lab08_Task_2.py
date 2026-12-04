from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).with_name("data.csv"))
data = df[df["scenario"] == "02_MonthlySales"].copy()

data["Month"] = pd.to_datetime(data["study_hours"], format="%Y-%m")
data["Revenue"] = pd.to_numeric(data["exam_score"])
data = data.sort_values("Month")

plt.figure(figsize=(9, 5))
for company, group in data.groupby("school_type"):
    plt.plot(group["Month"].dt.strftime("%b"), group["Revenue"],
             marker="o", label=company)

plt.title("Monthly Revenue Trends (Jan - Jun 2023)")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
