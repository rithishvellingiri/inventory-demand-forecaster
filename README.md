# 📦 Inventory Demand Forecasting System (AI-Powered)

An end-to-end, production-ready system for predicting future product demand using **ARIMA** and **Long Short-Term Memory (LSTM)** neural networks. Built with **Streamlit**, **TensorFlow**, and **Plotly**.

## 🚀 Features

- **🔐 Secure Authentication**: Simple admin login system.
- **📊 Interactive Dashboard**: Real-time KPIs, sales trends, and seasonal pattern analysis.
- **📂 Data Management**: CSV upload support with automated cleaning and preprocessing.
- **🤖 Advanced Forecasting**:
  - **ARIMA**: High-speed statistical forecasting for baselines.
  - **LSTM**: Deep Learning model for capturing complex, non-linear patterns.
- **📦 Inventory Intelligence**: Automated reorder suggestions and safety stock alerts.
- **🐳 Docker Support**: Ready for containerized deployment.

## 🛠️ Tech Stack

- **Frontend**: Streamlit (Multi-page App)
- **Visuals**: Plotly, Matplotlib
- **ML Engine**: TensorFlow (Deep Learning), Statsmodels (Time Series), Scikit-Learn (Preprocessing)
- **Deployment**: Docker, Docker Compose

## 📁 Project Structure

```text
inventory-demand-forecasting/
│── app.py                   # Main entry & Auth
│── pages/
│   ├── 1_Dashboard.py       # KPI & Viz
│   ├── 2_Upload.py          # Data ingestion
│   ├── 3_Forecast.py        # ML Predictions
│── model/                   # Model storage
│── data/                    # CSV storage
│── utils/
│   ├── preprocessing.py     # Data cleaning
│   ├── forecasting.py       # ML logic
│   ├── data_gen.py          # Script for sample data
│── Dockerfile
│── docker-compose.yml
│── requirements.txt
│── README.md
```

## ⚙️ Setup Instructions

### 1️⃣ Local Setup

1. **Clone the repository** (or copy files).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   streamlit run app.py
   ```
4. **Login Credentials**:
   - **Username**: `admin`
   - **Password**: `admin123`

### 2️⃣ Docker Setup

Run the following command to build and start the system:
```bash
docker-compose up --build
```
The app will be available at `http://localhost:8501`.

## 📈 Future Improvements

- Add support for Transformer-based models (Temporal Fusion Transformers).
- Integrate with SQL databases for live data feeds.
- Implement multi-user role-based access control (RBAC).
- Expand alerting system to send emails/Slack notifications.

---
Developed for high-impact inventory management demos.
