import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

marks = {
    'Name': ['james', 'jack', 'harry', 'Matoo', 'Gracy'],
    'MATH': [78, 85, 62, 90, 55],
    'SCE': [65, 95, 80, 88, 76],
    'ENG': [72, 78, 88, 85, 80],
    'PHY': [80, 70, 75, 90, 85]
}
df = pd.DataFrame(marks)
df["Average"] = df[["MATH", "SCE", "ENG", "PHY"]].mean(axis=1)

plt.figure(figsize=(8,5))
df_melted = df.melt(id_vars="Name", value_vars=["MATH", "SCE", "ENG", "PHY"], 
                    var_name="Subject", value_name="Marks")
sns.lineplot(x="Name", y="Marks", hue="Subject", marker="o", data=df_melted)
plt.title("Trend of Marks per Subject")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.savefig("line_chart.png")

plt.figure(figsize=(6,5))
avg_subjects = df[["MATH", "SCE", "ENG", "PHY"]].mean().reset_index()
avg_subjects.columns = ["Subject", "Average"]
sns.barplot(x="Subject", y="Average", hue="Subject", data=avg_subjects, palette="Blues_d", legend=False)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
for index, row in avg_subjects.iterrows():
    plt.text(index, row.Average + 0.5, round(row.Average, 1), ha='center', fontsize=10)
plt.savefig("bar_chart.png")

plt.figure(figsize=(6,5))
sns.histplot(df["MATH"], bins=5, kde=True, color="green")
plt.title("Distribution of Math Marks")
plt.xlabel("Math Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png")

plt.figure(figsize=(6,5))
sns.scatterplot(x="MATH", y="PHY", data=df, color="orange", edgecolor="black", s=100)
plt.title("Math vs Physics Marks")
plt.xlabel("Math Marks")
plt.ylabel("Physics Marks")
plt.savefig("scatter_plot.png")
