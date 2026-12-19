import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="EduPro Student Analytics",
    page_icon="🎓",
    layout="wide"
)

# Dashboard title
st.title("🎓 EduPro Student Analytics Dashboard")
# Sidebar Navigation
st.sidebar.title("🎓 EduPro Analytics")
st.sidebar.markdown("---")

st.sidebar.markdown("### Dashboard Sections")
st.sidebar.markdown("""
- 📊 Project Overview
- 👩‍🎓 Learner Profile Explorer
- 📈 Student Cluster Analysis
- 🎯 Course Recommendations
- 📉 Performance Comparison
- 🔍 Cluster Profile Insights
- 📥 Download Reports
- ⚙️ Project Methodology
- 🏆 Project Results
- 💻 Technologies Used
""")
st.subheader("Student Segmentation and Personalized Course Recommendation System")
st.markdown("""
Welcome to EduPro Analytics!

This platform analyses student learning behaviour, identifies learner
segments using clustering techniques, and provides personalized course
recommendations based on student preferences and learning patterns.

The dashboard also presents recommendation performance and
interactive student insights.
""")

st.markdown("---")

# Load project datasets
OUTPUT_DIR = "outputs"

@st.cache_data
def load_data():
    recommendations = pd.read_csv(
        os.path.join(OUTPUT_DIR, "EduPro_Improved_Final_Recommendations.csv")
    )

    comparison = pd.read_csv(
        os.path.join(OUTPUT_DIR, "EduPro_Method_Comparison.csv")
    )

    student_features = pd.read_csv(
        os.path.join(OUTPUT_DIR, "EduPro_Training_Student_Features.csv")
     )
    users = pd.read_excel("EduPro Online Platform.xlsx", sheet_name="Users")
    print(users.columns.tolist())
    

    return recommendations, comparison, student_features, users

recommendations, comparison, student_features, users = load_data()

# Dashboard overview
st.header("📊 Project Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Training Students", student_features.shape[0])

with col2:
    st.metric("Total Recommendations", recommendations.shape[0])

with col3:
    st.metric("Available Courses", 60)

st.markdown("---")

st.success("EduPro dashboard data loaded successfully!")


# Learner Profile Explorer
st.markdown("---")
st.header("👩‍🎓 Learner Profile Explorer")

student_ids = users["UserID"].astype(str).tolist()

selected_student = st.selectbox(
    "Select a Student ID",
    student_ids
)

student_match = student_features[
    student_features["UserID"].astype(str) == selected_student
]

user_profile = users[
    users["UserID"].astype(str) == selected_student
]

st.write("### Student Profile")

if not user_profile.empty:
    st.dataframe(
        user_profile[["UserID", "UserName", "Age", "Gender"]],
        hide_index=True
    )

if student_match.empty:
    st.info(
        "No training activity is available for this student."
    )
else:
    student = student_match.iloc[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Courses", int(student["TotalCourses"]))

    with col2:
        st.metric(
            "Average Spending",
            round(student["AverageSpending"], 2)
        )

    with col3:
        st.metric(
            "Average Course Rating",
            round(student["AverageCourseRating"], 2)
        )

    st.write("### Student Learning Details")
    st.dataframe(student.to_frame(name="Value"))

cluster_counts = student_features["Cluster"].value_counts().sort_index()

cluster_data = pd.DataFrame({
    "Student Segment": [
        "Occasional Learners" if cluster == 0 else "Frequent Learners"
        for cluster in cluster_counts.index
    ],
    "Number of Students": cluster_counts.values
})

col1, col2 = st.columns(2)

with col1:
    st.subheader("Cluster Distribution")
    st.bar_chart(
        cluster_data.set_index("Student Segment")
    )

with col2:
    st.subheader("Student Segment Details")
    st.dataframe(cluster_data, hide_index=True)

st.write("### Cluster Summary")
st.write(
    "Students are segmented into two groups based on their learning activity."
)


st.markdown("---")


# Personalized Course Recommendations
st.markdown("---")
st.header("🎯 Personalized Course Recommendations")

recommendation_student = st.selectbox(
    "Choose Student ID to view recommended courses",
    sorted(recommendations["UserID"].astype(str).unique()),
    key="recommendation_student"
)

student_recommendations = recommendations[
    recommendations["UserID"].astype(str) == recommendation_student
].sort_values(
    by="RecommendationScore",
    ascending=False
)

st.subheader(f"Recommended Courses for {recommendation_student}")

st.dataframe(
    student_recommendations[
        [
            "CourseName",
            "CourseCategory",
            "CourseLevel",
            "CourseRating",
            "RecommendationScore"
        ]
    ],
    hide_index=True,
    use_container_width=True
)

st.success("Personalized recommendations displayed successfully!")



# Recommendation Performance Comparison
st.markdown("---")
st.header("📈 Recommendation Performance Comparison")

st.subheader("Performance Metrics")

st.dataframe(
    comparison,
    hide_index=True,
    use_container_width=True
)

st.subheader("Original vs Improved Method")

chart_data = comparison.set_index("Metric")[
    ["Original Method", "Improved Method"]
]

st.bar_chart(chart_data)

st.success("Recommendation performance comparison displayed successfully!")


# Cluster Profile Insights
st.markdown("---")
st.header("🔍 Cluster Profile Insights")

cluster_profiles = student_features.groupby("Cluster")[
    [
        "TotalCourses",
        "AverageSpending",
        "AverageCourseRating",
        "EnrollmentFrequency",
        "DiversityScore",
        "LearningDepthIndex"
    ]
].mean().round(2)

cluster_profiles.index = [
    "Occasional Learners" if cluster == 0
    else "Frequent Learners"
    for cluster in cluster_profiles.index
]

st.subheader("Average Learning Behaviour by Student Segment")

st.dataframe(
    cluster_profiles,
    use_container_width=True
)

st.success("Cluster profile insights displayed successfully!")


# Download Project Reports
st.markdown("---")
st.header("📥 Download Project Reports")

col1, col2, col3 = st.columns(3)

with col1:
    st.download_button(
        label="Download Student Features",
        data=student_features.to_csv(index=False),
        file_name="EduPro_Student_Features.csv",
        mime="text/csv"
    )

with col2:
    st.download_button(
        label="Download Recommendations",
        data=recommendations.to_csv(index=False),
        file_name="EduPro_Personalized_Recommendations.csv",
        mime="text/csv"
    )

with col3:
    st.download_button(
        label="Download Performance Comparison",
        data=comparison.to_csv(index=False),
        file_name="EduPro_Performance_Comparison.csv",
        mime="text/csv"
    )


    # Project Methodology
st.markdown("---")
st.header("⚙️ Project Methodology")

st.markdown("""
**1. Data Preprocessing**
- Loaded and prepared student, course and transaction datasets.
- Checked data quality and missing values.

**2. Feature Engineering**
- Created student-level learning behaviour features.
- Analysed course activity, spending, ratings and learning diversity.

**3. Student Segmentation**
- Applied K-Means clustering.
- Identified Occasional Learners and Frequent Learners.

**4. Personalized Course Recommendation**
- Combined cluster popularity, course ratings, preferred categories and course levels.
- Generated five recommendations per student.

**5. Model Evaluation**
- Compared the original and improved recommendation methods.
- Evaluated Precision@5, Hit Rate@5 and Recommendation Coverage.
""")


# Project Results and Key Findings
st.markdown("---")
st.header("🏆 Project Results & Key Findings")

st.subheader("Recommendation System Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Precision@5",
        "5.22%"
    )

with col2:
    st.metric(
        "Hit Rate@5",
        "23.41%"
    )

with col3:
    st.metric(
        "Recommendation Coverage",
        "71.67%"
    )

st.subheader("Key Findings")

st.markdown("""
- The project successfully segmented students into two learning groups.
- The improved recommendation method achieved better Precision@5.
- Hit Rate@5 increased from 21.29% to 23.41%.
- Recommendation Coverage increased from 28.33% to 71.67%.
- The system generates five personalized course recommendations per student.
""")

st.info(
    "The improved method showed better results than the original "
    "cluster-based recommendation method across all three evaluation metrics."
)


# Technologies Used
st.markdown("---")
st.header("💻 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Programming & Development")
    st.markdown("""
    - Python
    - Google Colab
    - Visual Studio Code
    - Streamlit
    """)

with col2:
    st.subheader("Data Science Libraries")
    st.markdown("""
    - Pandas
    - NumPy
    - Scikit-learn
    - Matplotlib
    - Seaborn
    """)

st.success("EduPro is developed using Python and data science technologies.")

# EduPro Dashboard Footer
st.markdown("---")

st.markdown(
    """
    <div style="text-align: center; padding: 15px;">
        <h4>🎓 EduPro Student Analytics</h4>
        <p>Student Segmentation and Personalized Course Recommendation System</p>
        <p>Education Analytics | Data Science Project</p>
        <small>Developed using Python and Streamlit</small>
    </div>
    """,
    unsafe_allow_html=True
)