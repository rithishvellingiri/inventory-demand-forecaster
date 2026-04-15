import pandas as pd
import numpy as np
import os
from utils.forecasting import train_arima, train_lstm, save_model
from utils.preprocessing import clean_data, normalize_data, prepare_lstm_data

def bulk_train():
    print("Starting Enterprise Bulk Model Training...")
    
    if not os.path.exists('data/sample_sales_data.csv'):
        print("Error: Dataset not found. Please run data_gen.py first.")
        return

    df = pd.read_csv('data/sample_sales_data.csv')
    df = clean_data(df)
    
    product_ids = df['Product_ID'].unique()
    os.makedirs('model', exist_ok=True)
    
    for pid in product_ids:
        print(f"Training models for {pid}...")
        prod_df = df[df['Product_ID'] == pid].sort_values('Date')
        sales_series = prod_df.set_index('Date')['Sales']
        
        # 1. Train ARIMA
        try:
            arima_fit = train_arima(sales_series)
            save_model(arima_fit, f'model/arima_{pid}.pkl')
            print(f"   [OK] ARIMA saved for {pid}")
        except Exception as e:
            print(f"   [ERR] ARIMA failed for {pid}: {e}")
            
        # 2. Train LSTM
        try:
            scaled_data, scaler = normalize_data(prod_df, 'Sales')
            n_steps = 7
            X, y = prepare_lstm_data(scaled_data, n_steps)
            lstm_model = train_lstm(X, y, epochs=5) # Lower epochs for fast bulk training
            save_model(lstm_model, f'model/lstm_{pid}.h5')
            print(f"   [OK] LSTM saved for {pid}")
        except Exception as e:
            print(f"   [ERR] LSTM failed for {pid}: {e}")

    print("Bulk Training Complete. System Synchronized.")

if __name__ == "__main__":
    bulk_train()
