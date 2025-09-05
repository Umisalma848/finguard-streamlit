# 🛡️ FinGuard - Securities Fraud Detection System

**A hackathon project for SEBI Safe Space theme - protecting investors from securities fraud in the digital age.**

<p align="center">
<img width="653" height="347" alt="Screenshot 2025-09-05 125628" src="https://github.com/user-attachments/assets/0d8e9337-8392-42e7-bc89-7573756afb80" />
</p>

## 🎯 Project Overview

FinGuard is an intelligent fraud detection prototype designed to identify and flag potentially fraudulent securities content across social media platforms. Built specifically for the SEBI Safe Space hackathon, this system helps protect retail investors from falling victim to investment scams and fraudulent advisory services.

## 🎥 Demo Video
👉 [Watch the demo here]

https://github.com/user-attachments/assets/f955ead5-395a-4a28-9272-821ddab6a273


## ✨ Key Features

### 🔍 Fraud Check Tool
- **Advisor Credential Verification**: Cross-check advisor names against registered database
- **Keyword Analysis**: Advanced pattern matching for suspicious phrases
- **Risk Scoring**: Intelligent scoring algorithm (0-100 scale)
- **Multi-platform Support**: Twitter, Telegram, WhatsApp, Instagram, Facebook, YouTube
- **Real-time Analysis**: Instant fraud assessment with detailed breakdown

### 📊 Dashboard
- **Analytics Overview**: Total posts analyzed, risk distribution
- **Visual Insights**: Interactive charts and trend analysis  
- **Historical Data**: Track analysis history with timestamps
- **Export Functionality**: Download results as CSV for reporting
- **Risk Metrics**: Average risk scores and pattern identification

### 📡 Market Watch
- **Live Monitoring**: Real-time suspicious content feed (simulated)
- **Platform Tracking**: Monitor across multiple social platforms
- **Auto-refresh**: Dynamic updates every 10 seconds
- **Risk Categorization**: Color-coded severity levels
- **Trending Analysis**: Identify most active platforms and patterns

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Git (for cloning)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/umisalma848/finguard-streamlit.git
   cd finguard-streamlit
   ```

2. **Create and activate virtual environment**
   
   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   
   **macOS/Linux:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   Navigate to: http://localhost:8501

## 📂 Project Structure

```
finguard-streamlit/
├── app.py                 # Main Streamlit application
├── detector.py            # Fraud detection logic and algorithms  
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── data/
│   └── mock_advisors.csv # Sample registered advisors database
└── .venv/                # Virtual environment (auto-created)
```

## 🔧 Technical Implementation

### Core Technologies
- **Frontend**: Streamlit (Python web framework)
- **Data Processing**: Pandas for data manipulation
- **Analysis Engine**: Custom fraud detection algorithms
- **Future ML**: Scikit-learn integration ready
- **Visualization**: Native Streamlit charts and metrics

### Detection Algorithms

1. **Credential Verification**
   - Database lookup against registered advisors
   - Case-insensitive name matching
   - Registration status validation

2. **Keyword Analysis**
   - Pattern matching for 40+ suspicious phrases
   - Risk scoring based on keyword severity
   - Regex patterns for unrealistic return claims
   - Pressure tactic identification

3. **Risk Calculation**
   ```python
   Total Risk = Keyword Risk
