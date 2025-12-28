import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# global variable
kmeans = None

def find_optimal_clusters(rfm_scaled):
   "" Determine optimal number of clusters""

   wcss = []
   silhouette_scores = []
   cluster_range =list(range(2, 11))

   for k in cluster_range:
       kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
       kmeans.fit(rfm_scaled)
       wcss.append(kmeans.inertia_)

       score = silhouette_score(rfm_scaled, kmeans.labels_)
       silhouette_scores.append(score)

    optimal_k = cluster_range[np.argmax(silhouette_scores)]

    return (
       "cluster_range": cluster_range,
       "wcss": wcss,
       "silhouette_score": silhouette_score,
       "optimal_k": optical_k,
       "best_silhouette": max(silhouette_score)




def apply clustering(rfm_scaled, rfm, optimal_k=None):
      ""Apply k means clustering clearly without global""

    if optimal_k is None:
       results = find_optimal_clusters(rfm_scaled)
       optimal_k = results["optimal_k"]

    kmeans = KMeans(n_clusters=optical_k, random_state=42, n_init=10)
    RFM_with_demographics =RFM_with_demographics.copy()
    RFM_with_demographics['Cluster'] = kmeans.fit_predict(rfm_scaled)

    cluster_analysis = RFM_with_demographics.groupby('Cluster').agg({
      'Recency' : 'mean',
      'Frequency' :'mean',
      'Monetary' : 'mean',
      'R_Score' : 'mean',
      'F_Score' : 'mean',
      'M_Score' : 'mean',
      'CustomerID' : 'count',
      'CustAccountBalance' : 'mean',
      'CustGender' : lambda x : x.mode()[0] if len(x.mode()) > 0 else 'Unknown'
}).round(2)

    cluster_analysis.columns = [
    'Avg_Recency','Avg_Frequency', 'Avg_Monetary', 'Avg_R_Score', 'Avg_F_Score', 'Avg_M_Score','Count','Avg_Account_Balance','Most_Common_Gender',
      
    ]    

    return cluster_analysis, rfm , optimal_k

def assign_cluster_name(stats):
    recency = stats['Avg_Recency']
    frequency = stats['Avg_Frequency']
    monetary = stats['Avg_Monetary']

    if recency > 365:
      if monetary > 20000:
         return "High Value Dormant Customers"
      else:
         return"Low Value Dormant Customers"

    elif recency > 180:
      if monetary > 20000:
         return "High Value Inactive Customers"
      else:
         return "Low Value Inactive Customers"


    if frequency > 10 and monetary > 30000:
        return "High Value Active Customers"
    elif frequency > 10 and monetary < 10000:
        return "Low Value Active Customers"
    else:
        return "Regular Customers"

def assign_cluster_names(RFM_with_demographics)
    RFM_with_demographics =RFM_with_demographics .copy()
    RFM_with_demographics['Cluster_Name']= RFM_with_demographics['Cluster'].map(lambda x: assign_cluster_name(cluster_analysis.loc[x]))

    return RFM_with_demographics