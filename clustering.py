import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score

from student_features import student_features


# 1. Select numerical features for clustering
features = student_features[
    [
        "TotalCourses",
        "AverageSpending",
        "AverageCourseRating",
        "EnrollmentFrequency",
        "AverageCoursesPerCategory",
        "DiversityScore",
        "LearningDepthIndex"
    ]
].copy()


# 2. Scale the features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)


# 3. Apply K-Means Clustering
kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

kmeans_labels = kmeans.fit_predict(scaled_features)

kmeans_score = silhouette_score(
    scaled_features,
    kmeans_labels
)


# 4. Apply Hierarchical Clustering
hierarchical = AgglomerativeClustering(
    n_clusters=2
)

hierarchical_labels = hierarchical.fit_predict(
    scaled_features
)

hierarchical_score = silhouette_score(
    scaled_features,
    hierarchical_labels
)


# 5. Create clustering results
clustering_results = features.copy()

clustering_results["KMeansCluster"] = kmeans_labels
clustering_results["HierarchicalCluster"] = hierarchical_labels


# 6. Save results
clustering_results.index.name = "UserID"

clustering_results.to_csv(
    "outputs/EduPro_Clustering_Results.csv"
)


# 7. Display results
print("\n--- K-Means Clustering ---")
print(clustering_results["KMeansCluster"].value_counts())

print("\nK-Means Silhouette Score:", round(kmeans_score, 4))

print("\n--- Hierarchical Clustering ---")
print(clustering_results["HierarchicalCluster"].value_counts())

print(
    "\nHierarchical Silhouette Score:",
    round(hierarchical_score, 4)
)

print("\n--- First Five Clustering Results ---")
print(clustering_results.head())

print("\nClustering completed successfully!")
print("Results saved in the outputs folder.")