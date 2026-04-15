import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from pmdarima import auto_arima
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os

def train_arima(series, order=(1, 1, 1), seasonal_order=(1, 1, 1, 7)):
    """Train SARIMA model."""
    model = SARIMAX(series, order=order, seasonal_order=seasonal_order)
    model_fit = model.fit(disp=False)
    return model_fit

def forecast_arima(model_fit, steps=30):
    """Forecast using SARIMA."""
    forecast = model_fit.get_forecast(steps=steps)
    return forecast.predicted_mean

def train_lstm(X_train, y_train, epochs=20, batch_size=32):
    """Train LSTM model."""
    model = Sequential([
        LSTM(units=50, return_sequences=True, input_shape=(X_train.shape[1], 1)),
        Dropout(0.2),
        LSTM(units=50),
        Dropout(0.2),
        Dense(units=1)
    ])
    
    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, verbose=0)
    return model

def forecast_lstm(model, last_steps, steps=30):
    """Recursive forecast using LSTM."""
    forecasts = []
    current_batch = last_steps.reshape((1, last_steps.shape[0], 1))
    
    for _ in range(steps):
        pred = model.predict(current_batch, verbose=0)[0]
        forecasts.append(pred)
        current_batch = np.append(current_batch[:, 1:, :], [[pred]], axis=1)
        
    return np.array(forecasts).flatten()

def calculate_metrics(actual, predicted):
    """Calculate MAE, RMSE, and MAPE."""
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100
    return {
        'MAE': round(mae, 2),
        'RMSE': round(rmse, 2),
        'MAPE': f"{round(mape, 2)}%"
    }

def save_model(model, path):
    """Save model to disk."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if path.endswith('.h5') or path.endswith('.keras'):
        model.save(path)
    else:
        joblib.dump(model, path)

def load_model(path):
    """Load model from disk."""
    if not os.path.exists(path):
        return None
    if path.endswith('.h5') or path.endswith('.keras'):
        return tf.keras.models.load_model(path)
    else:
        return joblib.load(path)
