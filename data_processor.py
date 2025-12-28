import pandas as pd 
import numpy as np 
from datetime import datetime
import os




def fetch_data(csv_file_path):

    try:
        # check if file exists
        if not os.path.exists(csv_file_path):
            print(f" CSV file not found:(csv_file_path)")
            return None

            # Read CSV file
            df = pd.read_csv(csv_file_path)
            print(f"Successfully loaded {len(df)} transactions from {csv_file_path}")
            return df

            except Exception as e:
                print(f"Error loading data from CSV: {str(e}")
                return None






                def preprocess_df(df):
                    """ preprocess the transaction data with consistency checks."""
                    if df is None:
                        print("No data available, please fetch data first.")
                        return None

            
                    total_missing = df.isnull().sum().sum()
                    total missing

                    # dropping duplicated transaction id
                    duplicate_rows = df.drop_duplicates(subset=['TransactionID'])

                    unique_customers = duplicate_rows['CustomerID'].nunique()
                    unique_customers

                    # Ensure proper datetime format
                    df['TransactionDate'] = pd.to_datetime(df['TransactionDate'])
                    return df
            
                    def calaculate_rfm_metrics(data):
                        """calculate RFM metrics"""
                        if df is None:
                            print("No data available.please fetch and preprocess data first."
                            )
                    referenece_date = df'TransactionDate'].max() + pd.Timedelta(days=1)

                        rfm = df.groupby('CustomerID').agg({
                          'TransactionDate': lambda x: (reference_date - x.max()).days, # Recency
                          'TransactionID': 'count', # Frequency
                          'TransactionAmount': 'sum' # Monetary
                        }).reset_index()

                        rfm.columns = ['CustomerID', 'Recency', 'Frequency', 'Monetary']

                        # Add customer demographics
                        customer_demographics = df.groupby('CustomerID').agg({
                             'CustomerDOB': 'first',
                             'CustGender': 'first',
                             'CustLocation': 'first',
                             'CustAccountBalance': 'last'
                        }).reset_index()

                        rfm= pd.merge(rfm, customer_demographics, on='CustomerID', how='left')
                        return rfm

                        
                      
