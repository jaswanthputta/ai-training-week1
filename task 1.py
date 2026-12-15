import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("employees.csv")

# TASK 1: Bar chart - Average salary by department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{bar.get_height():.0f}",
        ha="center"
    )

plt.savefig("bar_chart.png")
plt.close()


# TASK 2: Histogram - Salary distribution
plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("histogram.png")
plt.close()


# TASK 3: Scatter plot - Employee ID vs Salary
plt.figure(figsize=(8, 5))

for dept in df["department"].unique():
    data = df[df["department"] == dept]

    plt.scatter(
        data["id"],
        data["salary"],
        label=dept
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("scatter_plot.png")
plt.close()


# TASK 4: Line chart - Monthly sales
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("line_chart.png")
plt.close()

print("All charts generated successfully!")
