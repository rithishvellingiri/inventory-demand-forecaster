import pandas as pd
import numpy as np
from datetime import datetime
import os

def generate_sample_data(output_path='data/sample_sales_data.csv'):
    np.random.seed(42)
    start_date = datetime(2022, 1, 1)
    end_date = datetime(2023, 12, 31)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Product Mapping
    product_mapping = {
        'PROD_001': 'Ultralight Laptop',
        'PROD_002': 'Noise Cancelling Headphones',
        'PROD_003': '4K OLED Display',
        'PROD_004': 'Mechanical Keyboard',
        'PROD_005': 'Ergonomic Gaming Mouse',
        'PROD_006': 'Smartphone Pro Max',
        'PROD_007': 'Smart Tablet Air',
        'PROD_008': 'Wireless Earbuds',
        'PROD_009': 'Smart Watch Series X',
        'PROD_010': 'Mini PC Workstation'
    }
    
    products = list(product_mapping.keys())
    stores = ['STORE_A', 'STORE_B', 'STORE_C']
    
    data = []
    
    for product_id in products:
        product_name = product_mapping[product_id]
        
        # Base demand for the product
        base_demand = np.random.randint(50, 200)
        # Seasonal trend (yearly)
        seasonality = 15 * np.sin(np.arange(len(date_range)) * (2 * np.pi / 365))
        # Weekly trend (weekend peaks)
        weekly_pattern = np.array([1.2 if d.weekday() >= 5 else 0.8 for d in date_range])
        
        for store in stores:
            # Sales with noise
            sales = base_demand + seasonality + (base_demand * 0.1 * np.random.randn(len(date_range)))
            sales = sales * weekly_pattern
            sales = np.maximum(sales, 0).astype(int)
            
            # Price logic
            base_price = np.random.uniform(50, 2000)
            
            for i, date in enumerate(date_range):
                discount = 0
                if np.random.random() < 0.1: # 10% chance of discount
                    discount = np.round(np.random.uniform(0.05, 0.3), 2)
                
                data.append({
                    'Date': date,
                    'Product_ID': product_id,
                    'Product_Name': product_name, # New Column
                    'Store': store,
                    'Sales': sales[i],
                    'Price': round(base_price * (1 - discount), 2),
                    'Discount': discount
                })
                
    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Enhanced sample data generated at {output_path}")
    return df

if __name__ == "__main__":
    generate_sample_data()
