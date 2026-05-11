# 🇦🇪 Dubai Corporate Culture Explorer

A premium, interactive Streamlit application designed to explore the dynamic corporate landscape of Dubai. This tool provides a comprehensive analysis of various sectors, regulatory frameworks, and cultural nuances to help professionals and businesses navigate the Middle East's premier business hub.

## 🚀 Features

- **🏠 Overview Dashboard**: Key metrics and universal cultural pillars of the Dubai ecosystem.
- **🏢 Sector Explorer**: Deep-dives into Finance, Tech, Energy, Healthcare, and more with dedicated culture radars.
- **⚖️ Free Zone vs Mainland**: Comparative analysis of the dual economic structure and its cultural implications.
- **📈 Salary & Benefits**: Tax-free income benchmarks, cost of living data, and standard expat benefit packages.
- **📅 Evolution Timeline**: Historical milestones from 1971 to the present day.
- **👤 Employee Personas**: Real-world profiles and generational dynamics in the workplace.
- **🧭 Culture Compass**: An interactive assessment to find your ideal sector match based on personal preferences.
- **📋 Practical Guide**: Essential knowledge on labor laws, visa types, and cultural do's and don'ts.

## 🛠️ Technology Stack

- **Python 3.12+**
- **Streamlit**: Application framework.
- **Plotly**: Interactive data visualizations.
- **Pandas**: Data manipulation and analysis.
- **Custom CSS**: Luxury-themed UI/UX.

## 📦 Project Structure

```text
Dubai_Corporate_Culture/
├── main.py            # Main application entry point and routing
├── data.py            # Centralized data constants and sector information
├── styles.py          # Custom CSS for the "Dubai Luxury" theme
├── charts.py          # Plotly visualization helper functions
├── requirements.txt   # Project dependencies for deployment
└── README.md          # Project documentation
```

## 💻 Local Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Dubai_Corporate_Culture
   ```

2. **Set up a virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   streamlit run main.py
   ```

## 🌐 Deployment

This application is optimized for deployment on **Streamlit Community Cloud**.

1. Push the code to a GitHub repository.
2. Connect your GitHub account to [Streamlit Cloud](https://share.streamlit.io/).
3. Select the repository and the `main.py` file to deploy.

---
*Built with ❤️ for the Dubai professional community. Data compiled from DIFC, MOHRE, and DED reports (2025-2026).*
