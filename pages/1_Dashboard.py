import streamlit as st
import pandas as pd
import plotly.express as px
from utils.preprocessing import clean_data, feature_engineering

def show_dashboard():
    # Page setup (handled by app.py's global CSS, but we keep config)
    st.set_page_config(page_title="Executive Dashboard", layout="wide")
    
    if "password_correct" not in st.session_state or not st.session_state["password_correct"]:
        st.warning("Please login first on the main page.")
        st.stop()
        
    st.title("📊 Executive Insights Dashboard")
    
    # Load data
    if "data" not in st.session_state:
        try:
            df = pd.read_csv('data/sample_sales_data.csv')
            df = clean_data(df)
            st.session_state['data'] = df
        except:
            st.error("Data repository not found. Please refresh data on the Upload page.")
            st.stop()
    
    df = st.session_state['data']
    
    # Premium KPI Row
    total_sales = df['Sales'].sum()
    avg_sales = df['Sales'].mean()
    unique_prods = df['Product_Name'].nunique() # Using names
    
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Aggregate Sales", f"{total_sales:,}", delta="+12%")
    with m2:
        st.metric("Daily Velocity", f"{avg_sales:.1f} Units", delta="+4%")
    with m3:
        st.metric("Active Catalog", f"{unique_prods} Items")
    
    st.markdown("---")
    
    # Visual Analytics
    col_a, col_b = st.columns([1.2, 1])
    
    with col_a:
        st.markdown("### 📈 Tactical Sales Trajectory")
        daily_sales = df.groupby('Date')['Sales'].sum().reset_index()
        fig_trend = px.area(daily_sales, x='Date', y='Sales', color_discrete_sequence=['#00f2fe'])
        fig_trend.update_layout(
            template="plotly_dark", 
            plot_bgcolor='rgba(0,0,0,0)', 
            paper_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)')
        )
        st.plotly_chart(fig_trend, use_container_width=True)
        
    with col_b:
        st.markdown("### 📦 High-Performance Assets")
        # Use Product_Name for the bar chart
        prod_sales = df.groupby('Product_Name')['Sales'].sum().sort_values(ascending=True).reset_index()
        fig_prod = px.bar(prod_sales, y='Product_Name', x='Sales', orientation='h', 
                          color='Sales', color_continuous_scale='Viridis')
        fig_prod.update_layout(
            template="plotly_dark", 
            plot_bgcolor='rgba(0,0,0,0)', 
            paper_bgcolor='rgba(0,0,0,0)',
            yaxis=dict(title=None)
        )
        st.plotly_chart(fig_prod, use_container_width=True)
        
    # Seasonal Intelligence
    st.markdown("### 🗓️ Seasonal Demand Intelligence")
    df_feat = feature_engineering(df)
    weekday_map = {0:'Mon', 1:'Tue', 2:'Wed', 3:'Thu', 4:'Fri', 5:'Sat', 6:'Sun'}
    df_feat['Weekday_Name'] = df_feat['Weekday'].map(weekday_map)
    weekly_sales = df_feat.groupby('Weekday_Name')['Sales'].mean().reindex(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']).reset_index()
    
    fig_weekly = px.line(weekly_sales, x='Weekday_Name', y='Sales', markers=True, 
                         line_shape='spline', color_discrete_sequence=['#4facfe'])
    fig_weekly.update_layout(
        template="plotly_dark", 
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(title=None, showgrid=False)
    )
    st.plotly_chart(fig_weekly, use_container_width=True)

if __name__ == "__main__":
    show_dashboard()
