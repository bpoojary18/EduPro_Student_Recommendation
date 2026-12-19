import pandas as pd
import numpy as np

# Load the EduPro dataset

file = "EduPro Online Platform.xlsx"

users = pd.read_excel(file, sheet_name="Users")
teachers = pd.read_excel(file, sheet_name="Teachers")
courses = pd.read_excel(file, sheet_name="Courses")
transactions = pd.read_excel(file, sheet_name="Transactions")


print("All datasets loaded successfully!")

print("\nUsers:", users.shape)
print("Teachers:", teachers.shape)
print("Courses:", courses.shape)
print("Transactions:", transactions.shape)

print("\n--- Missing Values ---")

print("\nUsers:")
print(users.isnull().sum())

print("\nTeachers:")
print(teachers.isnull().sum())

print("\nCourses:")
print(courses.isnull().sum())

print("\nTransactions:")
print(transactions.isnull().sum())


print("\n--- Duplicate Records ---")

print("Users:", users.duplicated().sum())
print("Teachers:", teachers.duplicated().sum())
print("Courses:", courses.duplicated().sum())
print("Transactions:", transactions.duplicated().sum())


print("\n--- Data Types ---")

print("\nUsers:")
print(users.dtypes)

print("\nTeachers:")
print(teachers.dtypes)

print("\nCourses:")
print(courses.dtypes)

print("\nTransactions:")
print(transactions.dtypes)


print("\n--- Unique ID Check ---")

print("Users:", users["UserID"].nunique(), "/", len(users))
print("Teachers:", teachers["TeacherID"].nunique(), "/", len(teachers))
print("Courses:", courses["CourseID"].nunique(), "/", len(courses))
print("Transactions:", transactions["TransactionID"].nunique(), "/", len(transactions))


print("\n--- Relationship Validation ---")

print("Invalid UserIDs:",
      (~transactions["UserID"].isin(users["UserID"])).sum())

print("Invalid CourseIDs:",
      (~transactions["CourseID"].isin(courses["CourseID"])).sum())

print("Invalid TeacherIDs:",
      (~transactions["TeacherID"].isin(teachers["TeacherID"])).sum())


print("\n---Student Age Analysis ---")
print(users["Age"].describe())


import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.hist(users["Age"], bins=15, edgecolor="black")

plt.title("Student Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()


gender_counts = users["Gender"].value_counts()

plt.figure(figsize=(6, 5))

plt.bar(gender_counts.index, gender_counts.values)

plt.title("Student Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.show()

print(gender_counts)


course_data = transactions.merge(
    courses,
    on="CourseID",
    how="left"
)

category_counts = course_data["CourseCategory"].value_counts()

print("\n--- Course Category Analysis ---")
print(category_counts)


plt.figure(figsize=(12, 6))

category_counts.sort_values().plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Course Category Enrollment Distribution")
plt.xlabel("Number of Enrollments")
plt.ylabel("Course Category")

plt.tight_layout()
plt.show()


# Course Level Analysis

level_counts = course_data["CourseLevel"].value_counts()

print("\n--- Course Level Analysis ---")
print(level_counts)

plt.figure(figsize=(8, 5))
level_counts.plot(kind="bar", edgecolor="black")

plt.title("Course Level Distribution")
plt.xlabel("Course Level")
plt.ylabel("Number of Courses")

plt.tight_layout()
plt.show()


# Course Rating Analysis

rating_average = course_data["CourseRating"].mean()

print("\n--- Course Rating Analysis ---")
print("Average Course Rating:", rating_average)
print(course_data["CourseRating"].describe())


# Course Type Analysis

type_counts = transactions.merge(
    courses[["CourseID", "CourseType"]],
    on="CourseID"
)["CourseType"].value_counts()

print("\n--- Course Type Analysis ---")
print(type_counts)

plt.figure(figsize=(7, 5))
type_counts.plot(kind="bar", edgecolor="black")

plt.title("Free vs Paid Course Enrollments")
plt.xlabel("Course Type")
plt.ylabel("Number of Enrollments")

plt.tight_layout()
plt.show()


print("\n--- Merge Check ---")
print("Transactions rows:", len(transactions))
print("Courses rows:", len(course_data))
print("Unique Course IDs:", course_data["CourseID"].nunique())
print("Duplicate Course IDs:", course_data["CourseID"].duplicated().sum())


# Payment Method Analysis

payment_counts = transactions["PaymentMethod"].value_counts()

print("\n--- Payment Method Analysis ---")
print(payment_counts)

plt.figure(figsize=(8, 5))
payment_counts.plot(kind="bar", edgecolor="black")

plt.title("Payment Method Distribution")
plt.xlabel("Payment Method")
plt.ylabel("Number of Transactions")

plt.tight_layout()
plt.show()


# Monthly Enrollment Analysis

transactions["TransactionDate"] = pd.to_datetime(
    transactions["TransactionDate"]
)

monthly_enrollments = transactions["TransactionDate"].dt.month.value_counts().sort_index()

print("\n--- Monthly Enrollment Analysis ---")
print(monthly_enrollments)

plt.figure(figsize=(10, 5))
monthly_enrollments.plot(kind="line", marker="o")

plt.title("Monthly Enrollment Trend")
plt.xlabel("Month")
plt.ylabel("Number of Enrollments")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.show()