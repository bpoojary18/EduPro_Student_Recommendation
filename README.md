EduPro – Student Segmentation and Personalized Course Recommendation System

Project Overview

EduPro is an Education Analytics project that focuses on understanding student learning behaviour and recommending suitable courses based on individual learning preferences.

The project uses student transaction data, course information and machine learning techniques to segment learners and generate personalized course recommendations.

Objectives

- Analyse student learning and enrolment patterns.
- Identify different student learning segments.
- Apply K-Means and Hierarchical Clustering.
- Develop a personalized course recommendation system.
- Evaluate recommendation performance using suitable metrics.
- Present insights through an interactive Streamlit dashboard.

Dataset

The project uses the EduPro Online Platform dataset, which contains four sheets:

- Users
- Teachers
- Courses
- Transactions

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Google Colab
- Visual Studio Code

Methodology

1. Data Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Student Feature Engineering
5. Student Segmentation using K-Means and Hierarchical Clustering
6. Personalized Course Recommendation
7. Recommendation Evaluation
8. Interactive Dashboard Development

Machine Learning Methods

Student Segmentation

- K-Means Clustering
- Hierarchical Clustering

Recommendation Techniques

- Content-Based Filtering
- Similar Learner Profiles
- Cluster-Based Popularity
- Weighted Personalized Recommendation

Project Results

Evaluation Metric| Improved Model
Precision@5| 5.22%
Hit Rate@5| 23.41%
Recommendation Coverage| 71.67%

K-Means Silhouette Score: 0.5317

Hierarchical Clustering Silhouette Score: 0.5163

Dashboard Features

- Project Overview
- Learner Profile Explorer
- Student Cluster Analysis
- Personalized Course Recommendations
- Recommendation Performance Comparison
- Cluster Profile Insights
- Downloadable Project Reports
- Project Methodology and Key Findings

Project Structure

EduPro_Student_Recommendation/
│
├── app.py
├── data_cleaning.py
├── student_features.py
├── clustering.py
├── Edupro Online Platform.xlsx
├── README.md
│
└── outputs/
    ├── EduPro_Improved_Course_Data.csv
    ├── EduPro_Improved_Final_Recommendation.csv
    ├── EduPro_Method_Comparison.csv
    ├── EduPro_Training_Cluster_Popularity.csv
    └── EduPro_Training_Student_Features.csv

Running the Dashboard

Install the required Python libraries in your environment, then run:

python -m streamlit run app.py

Conclusion

The EduPro project demonstrates how data analytics and machine learning can be used to understand student learning behaviour and provide personalized course recommendations.

The interactive dashboard makes it easier to explore student profiles, analyse learner segments and evaluate recommendation performance.