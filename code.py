# Customer Segmentation Analysis using K-Means
# Fixed version: handles categorical columns properly

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Load Dataset
df = pd.read_csv("D:\MyPrograms\projects\customer_segementation_analysis\Mall_Customers.csv")

# Preview data
print(df.head())

# 2. Encode Gender (convert Male/Female to numeric)
df['Gender'] = df['Gender'].map({'Male': 0, 'Female': 1})

# 3. Select relevant features for clustering
X = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)', 'Gender']]

# 4. Handle missing values only for numeric columns
X = X.fillna(X.mean())

# 5. Exploratory Data Analysis
sns.pairplot(df[['Age','Annual Income (k$)','Spending Score (1-100)']])
plt.show()

sns.heatmap(df[['Age','Annual Income (k$)','Spending Score (1-100)','Gender']].corr(), annot=True, cmap="coolwarm")
plt.show()

# 6. Feature Scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 7. Elbow Method to find optimal clusters
inertia = []
for k in range(1,11):
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X_scaled)
    inertia.append(km.inertia_)

plt.plot(range(1,11), inertia, marker='o')
plt.xlabel('Number of clusters')
plt.ylabel('Inertia')
plt.title('Elbow Method for Optimal k')
plt.show()

# 8. Train Final K-Means Model
kmeans = KMeans(n_clusters=4, random_state=42)
df['Cluster'] = kmeans.fit_predict(X_scaled)

# 9. Visualize Clusters (Income vs Spending Score)
sns.scatterplot(x='Annual Income (k$)', y='Spending Score (1-100)', 
                hue='Cluster', data=df, palette='Set2')
plt.title("Customer Segmentation")
plt.show()

# 10. Analyze Cluster Characteristics
cluster_summary = df.groupby('Cluster').agg({
    'Age':'mean',
    'Annual Income (k$)':'mean',
    'Spending Score (1-100)':'mean',
    'Gender':'mean',
    'CustomerID':'count'
}).rename(columns={'CustomerID':'Num_Customers'})

print(cluster_summary)

# 11. Save Results
df.to_csv("customer_segments.csv", index=False)
print("Segmented data saved to customer_segments.csv")