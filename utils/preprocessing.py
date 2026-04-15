import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

def clean_data(df):
    """Basic cleaning and date conversion."""
    df = df.copy()
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Fill missing values if any
    df['Sales'] = df['Sales'].fillna(0)
    df['Price'] = df['Price'].fillna(df['Price'].mean())
    df['Discount'] = df['Discount'].fillna(0)
    
    return df

def feature_engineering(df):
    """Create time-based features."""
    df = df.copy()
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.weekday
    df['Quarter'] = df['Date'].dt.quarter
    
    # Lag features (previous day's sales)
    df = df.sort_values(['Product_ID', 'Date'])
    df['Prev_Day_Sales'] = df.groupby('Product_ID')['Sales'].shift(1).fillna(0)
    df['Rolling_Mean_7'] = df.groupby('Product_ID')['Sales'].transform(lambda x: x.rolling(window=7).mean()).fillna(0)
    
    return df

def prepare_lstm_data(series, n_steps):
    """Prepare data for LSTM (Windowing)."""
    X, y = [], []
    for i in range(len(series)):
        end_ix = i + n_steps
        if end_ix > len(series) - 1:
            break
        seq_x, seq_y = series[i:end_ix], series[end_ix]
        X.append(seq_x)
        y.append(seq_y)
    return np.array(X), np.array(y)

def normalize_data(df, target_col='Sales'):
    """Normalize demand data for LSTM."""
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(df[target_col].values.reshape(-1, 1))
    return scaled_data, scaler
