import pandas as pd

# load dataset
data = pd.read_csv("students.csv")

print("\nStudent Data:\n")
print(data.head())

# average marks
print("\nAverage Final Marks:", data["Final_Marks"].mean())

# top student
top = data[data["Final_Marks"] == data["Final_Marks"].max()]
print("\nTop Student:\n", top)



import matplotlib.pyplot as plt

# Attendance vs Final Marks graph
plt.scatter(data["Attendance"], data["Final_Marks"])
plt.xlabel("Attendance")
plt.ylabel("Final Marks")
plt.title("Attendance vs Final Marks")
plt.show()



# Total marks column
data["Total"] = data["Internal_Marks"] + data["Assignment_Marks"] + data["Final_Marks"]

# Percentage column
data["Percentage"] = data["Total"] / 3

# Pass/Fail column
data["Result"] = data["Final_Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print("\nUpdated Data:\n")
print(data.head())



import seaborn as sns

# Pass/Fail count
plt.figure(figsize=(6,4))
sns.countplot(x="Result", data=data)
plt.title("Pass/Fail Count")
plt.show()

# Insights print
pass_count = data[data["Result"]=="Pass"].shape[0]
fail_count = data[data["Result"]=="Fail"].shape[0]

print(f"\nPass Count: {pass_count}")
print(f"Fail Count: {fail_count}")



import matplotlib.pyplot as plt
import seaborn as sns

# Pass/Fail count bar chart
plt.figure(figsize=(6,4))
sns.countplot(x="Result", data=data)
plt.title("Pass/Fail Count")
plt.show()



data["Result"] = data["Final_Marks"].apply(lambda x: "Pass" if x>=40 else "Fail")



# Only numeric columns for correlation
numeric_data = data.select_dtypes(include='number')

plt.figure(figsize=(6,4))
corr = numeric_data.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()


# Top 5 students by Total Marks
top5 = data.sort_values(by="Total", ascending=False).head(5)
plt.figure(figsize=(8,4))
sns.barplot(x="Student_ID", y="Total", data=top5)
plt.title("Top 5 Students by Total Marks")
plt.show()
