# 📊 Customer Segmentation Analysis

## 📌 Project Overview
This project applies **K-Means clustering** to segment customers based on their demographic and spending behavior. The goal is to identify distinct customer groups that can help businesses design **targeted marketing strategies** and improve customer engagement.

---

## 🎯 Problem Statement
Businesses often struggle to understand customer diversity. By clustering customers into meaningful segments, companies can:
- Identify **high-value vs. low-value customers**
- Personalize marketing campaigns
- Optimize product recommendations
- Improve customer retention

---

## 🛠 Tools & Technologies
- **Python**: Pandas, NumPy, scikit-learn, Matplotlib, Seaborn  
- **Dataset**: [Mall Customer Segmentation Data (Kaggle)](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python)  
- **SQL (optional)**: For storing and querying segmented customer data  

---

## 📂 Dataset Description
The dataset contains information about 200 mall customers:
- **CustomerID**: Unique identifier  
- **Gender**: Male/Female  
- **Age**: Customer age  
- **Annual Income (k$)**: Income in thousands  
- **Spending Score (1–100)**: Score assigned based on customer behavior and spending nature  

---

## 🔎 Methodology
1. **Data Cleaning**  
   - Handle missing values  
   - Encode categorical variables (Gender → numeric)  

2. **Exploratory Data Analysis (EDA)**  
   - Distribution plots for Age, Income, Spending Score  
   - Correlation heatmap  

3. **Feature Scaling**  
   - Standardize features for clustering  

4. **Clustering (K-Means)**  
   - Use Elbow Method to determine optimal number of clusters  
   - Train K-Means model and assign cluster labels  

5. **Visualization**  
   - Scatter plots of clusters (Income vs Spending Score)  
   - Cluster summary statistics  

---

## 📈 Results
- Identified **4 distinct customer segments**:
  - High Income – High Spending  
  - High Income – Low Spending  
  - Low Income – High Spending  
  - Low Income – Low Spending  
- Cluster insights enable **targeted marketing strategies** (e.g., loyalty programs for high spenders, promotions for low spenders).

---


---

## 🚀 How to Run
```bash
# Clone repository
git clone https://github.com/yourusername/customer-segmentation.git

# Install dependencies
pip install -r requirements.txt

# Run script
python segmentation.py