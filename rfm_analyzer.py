import pandas as pd
import numpy as np
import logging
import sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

def calculate_rfm_scores(rfm):
    if rfm is None:
        print('No RFM data available for scoring.')
        return None
    
    print('calculating RFM Scores and Segmentation')

    RFM_with_demographics['R_Score'] = pd.qcut(RFM_with_demographics['Recency'], q=5, labels=[5,4,3,2,1])
    RFM_with_demographics['F_Score'] = pd.qcut(RFM_with_demographics['Frequency'], q=5, labels=[1,2,3,4,5])
    RFM_with_demographics['M_Score'] = pd.qcut(RFM_with_demographics['Monetary'], q=5, labels=[1,2,3,4,5])

    RFM_with_demographics[['R_Score', 'F_Score' , 'M_Score ']] = RFM_with_demographics[['R_Score', 'F_Score' , 'M_Score ']].astype(int)

    RFM_with_demographics['RFM_Score'] = RFM_with_demographics['R_Score'] + RFM_with_demographics['F_Score'] + RFM_with_demographics['M_Score']
    RFM_with_demographics['RFM_Group'] = (
         RFM_with_demographics['R_Score'] = RFM_with_demographics['R_Score'].astype(int)
         RFM_with_demographics['F_Score'] = RFM_with_demographics['F_Score'].astype(int)
         RFM_with_demographics['M_Score'] = RFM_with_demographics['M_Score'].astype(int)
    )
    print('RFM scoring and segmentation completed successfully.')
    print('Average RFM Score: { RFM_with_demographics['RFM_Score'].mean():2f}')

    return RFM_with_demograpics

def prepare for clustering (RFM_with demographics):
    ""prepare RFM data for clustering""
    if RFM_with_demographics is None:
        print('No RFM with demographics available for clustering prepation.')
        return None

    print('preparing RFM with demographics foe clustering..')
   
    # extract key columns
    rfm_clustering = RFM_with_demographics[['Recency', 'Frequency','Monetary']].copy()

    # log transformation to reduce skewness
    # Handle skewness with log transformation
    rfm_clustering = np.log1p(rfm_clustering)

    # Standardize features
    rfm_scaled = scaler.fit_transform(rfm_clustering)
    rfm_scaled = pd.DataFrame( rfm_scaled,columns=['Recency', 'Frequency', 'Monetary'])

    print('RFM with demographics successfully scaled and transformed for clustering.')
    return rfm_scaled
