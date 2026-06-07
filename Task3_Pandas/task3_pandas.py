import pandas as pd

# Load CSV file
df = pd.read_csv("employees.csv")

print("Original Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing salary with average salary
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

print("\nCleaned Data:")
print(df)

# Filter IT employees
it_employees = df[df["Department"] == "IT"]

print("\nIT Employees:")
print(it_employees)

# Average salary by department
avg_salary = df.groupby("Department")["Salary"].mean()

print("\nAverage Salary By Department:")
print(avg_salary)