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
            data = pd.read_csv(csv_file_path)
            print(f"Successfully loaded {len(data)} transactions from {csv_file_path}")
            return data

            except Exception as e:
                print(f"Error loadind data from CSV: {str(e}")
                return None






  def preprocess_data(data):
            """ preprocess the transaction data with consistency checks."""
            if data is None:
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
                        if data is None:
                            print("No data available.please fetch and preprocess data first."
                            )
                            return None
                        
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

                        RFM_with_demographics = pd.merge(rfm, customer_demographics, on='CustomerID', how='left')
                        return RFM_with_demographics


                            

                        
                      
