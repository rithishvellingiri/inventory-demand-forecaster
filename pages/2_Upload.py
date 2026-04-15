import streamlit as st
import pandas as pd
import os
from utils.preprocessing import clean_data

def show_upload():
    st.set_page_config(page_title="Data Upload", layout="wide")
    
    if "password_correct" not in st.session_state or not st.session_state["password_correct"]:
        st.warning("Please login first on the main page.")
        st.stop()
        
    st.title("📂 Data Ingestion")
    st.write("Upload your inventory sales data in CSV format.")
    
    # Template download
    st.markdown("### 📥 Download Template")
    template_data = {
        'Date': ['2024-01-01'],
        'Product_ID': ['PROD_001'],
        'Store': ['STORE_A'],
        'Sales': [100],
        'Price': [25.5],
        'Discount': [0.0]
    }
    template_df = pd.DataFrame(template_data)
    st.download_button(
        label="Download Sample CSV Template",
        data=template_df.to_csv(index=False),
        file_name="inventory_template.csv",
        mime="text/csv"
    )
    
    st.markdown("---")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            st.success("File uploaded successfully!")
            
            # Preview and Cleaning
            st.subheader("🔍 Data Preview")
            st.dataframe(df.head(), use_container_width=True)
            
            if st.button("Clean and Process Data"):
                with st.spinner("Processing..."):
                    df_clean = clean_data(df)
                    st.session_state['data'] = df_clean
                    st.session_state['data_loaded'] = True
                    # Saveto local storage
                    df_clean.to_csv('data/sample_sales_data.csv', index=False)
                    st.success("Data processed and saved to system!")
                    st.balloons()
                    
        except Exception as e:
            st.error(f"Error processing file: {e}")
            
    # Display current data status
    st.sidebar.markdown("### 📊 Status")
    if os.path.exists('data/sample_sales_data.csv'):
        st.sidebar.success("✅ System using existing dataset")
    else:
        st.sidebar.warning("⚠️ No data found. Please upload.")

if __name__ == "__main__":
    show_upload()
