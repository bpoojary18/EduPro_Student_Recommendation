import pandas as pd
import numpy as np


file_path = "EduPro Online Platform.xlsx"

users = pd.read_excel(file_path, sheet_name="Users")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

print("Dataset loaded successfully!")
print("Users:", users.shape)
print("Courses:", courses.shape)
print("Transactions:", transactions.shape)


student_data = transactions.merge(
    courses,
    on="CourseID",
    how="left"
)

print("\nStudent data created successfully!")
print("Shape:", student_data.shape)
print(student_data.head())



print("\nStudent information added!")
print("Shape:", student_data.shape)
print(student_data.head())


student_data = student_data.merge(
    users[["UserID", "UserName", "Age", "Gender"]],
    on="UserID",
    how="left"
)

print("\nStudent information added!")
print("Shape:", student_data.shape)
print(student_data.head())


total_courses = student_data.groupby("UserID")["CourseID"].count()

print("\n--- Total Courses Per Student ---")
print(total_courses.head())


average_spending = student_data.groupby("UserID")["Amount"].mean()

print("\n--- Average Spending Per Student ---")
print(average_spending.head())


average_rating = student_data.groupby("UserID")["CourseRating"].mean()

print("\n--- Average Course Rating Per Student ---")
print(average_rating.head())


enrollment_frequency = student_data.groupby("UserID")["TransactionDate"].nunique()

print("\n--- Enrollment Frequency ---")
print(enrollment_frequency.head())


preferred_category = (
    student_data.groupby("UserID")["CourseCategory"]
    .agg(lambda x: x.mode().iloc[0])
)

print("\n--- Preferred Course Category ---")
print(preferred_category.head())


preferred_level = (
    student_data.groupby("UserID")["CourseLevel"]
    .agg(lambda x: x.mode().iloc[0])
)

print("\n--- Preferred Course Level ---")
print(preferred_level.head())


average_courses_per_category = (
    student_data.groupby("UserID")["CourseCategory"]
    .count()
    / student_data.groupby("UserID")["CourseCategory"].nunique()
)

print("\n--- Average Courses Per Category ---")
print(average_courses_per_category.head())


diversity_score = (
    student_data.groupby("UserID")["CourseCategory"].nunique()
    / student_data.groupby("UserID")["CourseCategory"].count()
)

print("\n--- Diversity Score ---")
print(diversity_score.head())


advanced_courses = (
    student_data[student_data["CourseLevel"] == "Advanced"]
    .groupby("UserID")["CourseID"]
    .count()
)

learning_depth_index = (
    advanced_courses / total_courses
).fillna(0)

print("\n--- Learning Depth Index ---")
print(learning_depth_index.head())


student_features = pd.DataFrame({
    "TotalCourses": total_courses,
    "AverageSpending": average_spending,
    "AverageCourseRating": average_rating,
    "EnrollmentFrequency": enrollment_frequency,
    "PreferredCategory": preferred_category,
    "PreferredLevel": preferred_level,
    "AverageCoursesPerCategory": average_courses_per_category,
    "DiversityScore": diversity_score,
    "LearningDepthIndex": learning_depth_index
})

print("\n--- Final Student Features Table ---")
print(student_features.head())

print("\nTable Shape:", student_features.shape)


print("\n--- Missing Values ---")
print(student_features.isnull().sum())

print("\n--- Duplicate Student IDs ---")
print(student_features.index.duplicated().sum())


print("\nTotal Students:", student_features.shape[0])
print("Unique Students:", student_features.index.nunique())