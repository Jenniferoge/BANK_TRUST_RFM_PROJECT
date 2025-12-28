import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# initialize visual style
plt.style.Use('seaborn-v0_8')
sns.set_palette("hus1")


def generate_cluster_profiles(RFM_with_demographic):
    ""Generate summarized cluster profiles from RFM data""
    cluster_profiles = RFM_with_demographics .groupby('Cluster_Name') .agg({
        'Recency': ['mean', 'std'],
        'Frequency': ['mean', 'std'],
        'Monetary': ['mean', 'std'],
        'CustomerID': 'count',
        'CustAccountBalance': 'mean'
    }).round(2)


    # Flatten columns
    cluster_profiles.columns = ['_'.join(col).strip() for col in cluster_profiles.columns]
    cluster_profiles = cluster_profiles.rename(columns={
       'Recency_mean': 'Avg_Recency','Recency_std':'Std_Recency' ,
        'Frequency_mean': 'Avg_Frequency','Frequency_std':'Std_Frequency' ,
        'Monetary_mean': 'Avg_Monetary','Monetary_std':'Std_Monetary',
        'CustomerID_count': 'Customer_Count','CustAccountBalance_mean':'Avg_Account_Balance'
    })
    
    cluster_profiles['percentage'] = (cluster_profiles['Customer_Count'] / len(rfm)*100).round(2)
    return cluster_profiles


def plot_segmentation_distribution()
    "" Generate pie chart of customer segmentation distribution""
    segment_counts = RFM_with_demographics['Cluster_Name'].value_counts()
    colors = ['#FF6B6B', '#4ECDC4' , '#45B7D1' ,'#96CEB4' ,'#FFEAA7' ,'#DDA0DD''#98D868']
    explode = [0.05]*len(segment_counts)
    fig, ax = plt.subplots(figsize=(10, 6))
    wedges, texts, autotexts = ax.pie(
         segment_counts.values,
         labels=segment_counts.index,
         autopct=lambda p: f'{p:.1f}%\n({int(p*sum(segment_counts.values)/100):,})',
         startangle=100,
         colors=colors[:len(segment_counts)],
         explode=explode,
         shadow=True
    )

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')

    plt.title('RFM Customer Segmentation Distribution\n' , fontsize=16, fontweight='bold')
    plt.axis('equal')
    plt.show()
    plt.tight_layout()
    return fig



def plot_rfm_comparison(cluster_profiles):
    ""Generate bar chart comparing RFM metrics accross segments""
    rfm_metrics = ['Avg_Recency', 'Avg_Frequency', 'Avg_Monetary']
    x_pos = np.arange(len(cluster_profiles))
    bar_width = 0.25

    fig, ax =plt.subplots(figsize=(10,6)
    for i, metric in enumerate(rfm_metrics):
       values = cluster_profiles[metric].values
       if metric == 'Avg_Monetary':
          values = values / 1000 # Thousands
    ax.bar(x_pos + i*bar_width, values, bar_width, label=metric.replace('Avg', ""), alpha=0.8)

    ax.xlabel('Customer Segments')
    ax.ylabel('Values(Monetary in Thousands)')
    ax.title('Average RFM values by Customer Segments')
    ax.xticks(x_pos + bar_width, cluster_profiles.index, rotation=45)
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.tight_layout()
    return fig


def plot_segment_sizes(cluster_profiles):
    ""Generate horizontal bar chart comparing segment sizes""
    colors = colors = ['#FF6B6B', '#4ECDC4' , '#45B7D1' ,'#96CEB4' ,'#FFEAA7' ,'#DDA0DD' '#98D868']
    segment_sizes = cluster_profiles.sort_values('Customer_Count')['Customer_Count']

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(range(len(segment_sizes)),segment_sizes.values, color=colors[:len(segment_sizes)])
    ax.set_yticks(range(len(segment_sizes)), segment_sizes.index)
    ax.set_xlabel('Number of Customers')
    ax.set_title('Segment Size Comparison')

    for i, v in enumerate(segment_sizes.values):
        ax.text(v + 100, i, f'{v:,}', va='center', fontweight='bold')

    plt.tight_layout()
    return fig
