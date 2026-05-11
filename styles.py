# styles.py

MAIN_STYLE = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Inter:wght@300;400;500;600;700&display=swap');

    :root {
        --gold-primary: #D4AF37;
        --gold-light: #F4E4BC;
        --gold-dark: #AA8C2C;
        --navy: #0A1628;
        --navy-light: #1A2744;
        --navy-card: #111D32;
        --text-primary: #E8E8E8;
        --text-secondary: #A0AEC0;
        --accent-teal: #00D4AA;
        --accent-rose: #FF6B9D;
        --accent-cyan: #00D4FF;
    }

    .main {
        background: linear-gradient(135deg, #0A1628 0%, #1A2744 50%, #0D1B2A 100%);
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: var(--gold-primary) !important;
        letter-spacing: -0.02em;
    }

    .hero-title {
        font-size: 4rem !important;
        font-weight: 900 !important;
        background: linear-gradient(135deg, #D4AF37 0%, #F4E4BC 50%, #D4AF37 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem !important;
        animation: shimmer 3s ease-in-out infinite;
    }

    @keyframes shimmer {
        0%, 100% { filter: brightness(1); }
        50% { filter: brightness(1.3); }
    }

    .hero-subtitle {
        text-align: center;
        color: var(--text-secondary);
        font-size: 1.3rem;
        font-weight: 300;
        margin-bottom: 3rem;
    }

    .gold-line {
        height: 3px;
        background: linear-gradient(90deg, transparent, var(--gold-primary), transparent);
        margin: 2rem 0;
        border-radius: 2px;
    }

    .sector-card {
        background: linear-gradient(145deg, var(--navy-card), var(--navy-light));
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }

    .sector-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.1), transparent);
        transition: left 0.6s;
    }

    .sector-card:hover::before {
        left: 100%;
    }

    .sector-card:hover {
        transform: translateY(-8px);
        border-color: var(--gold-primary);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4), 0 0 30px rgba(212, 175, 55, 0.15);
    }

    .metric-box {
        background: linear-gradient(135deg, var(--navy-card), rgba(26, 39, 68, 0.8));
        border-left: 4px solid var(--gold-primary);
        border-radius: 12px;
        padding: 1.2rem;
        margin: 0.5rem 0;
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: var(--gold-primary);
        font-family: 'Playfair Display', serif;
    }

    .metric-label {
        font-size: 0.85rem;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }

    .detail-panel {
        background: linear-gradient(180deg, var(--navy-light), var(--navy));
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1rem;
    }

    .tag {
        display: inline-block;
        background: rgba(212, 175, 55, 0.15);
        color: var(--gold-light);
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        margin: 2px;
        border: 1px solid rgba(212, 175, 55, 0.3);
    }

    .progress-bar-custom {
        height: 8px;
        background: rgba(255,255,255,0.1);
        border-radius: 4px;
        overflow: hidden;
        margin: 8px 0;
    }

    .progress-bar-fill {
        height: 100%;
        border-radius: 4px;
        transition: width 1s ease-out;
    }

    .timeline-item {
        border-left: 2px solid var(--gold-primary);
        padding-left: 1.5rem;
        margin-left: 0.5rem;
        margin-bottom: 1.5rem;
        position: relative;
    }

    .timeline-item::before {
        content: '';
        position: absolute;
        left: -6px;
        top: 0;
        width: 10px;
        height: 10px;
        background: var(--gold-primary);
        border-radius: 50%;
    }

    .comparison-table th {
        background: linear-gradient(135deg, var(--gold-dark), var(--gold-primary)) !important;
        color: var(--navy) !important;
        font-weight: 700 !important;
    }

    .comparison-table td {
        background: var(--navy-card) !important;
        color: var(--text-primary) !important;
        border-bottom: 1px solid rgba(212, 175, 55, 0.1) !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(10, 22, 40, 0.6);
        padding: 8px;
        border-radius: 12px;
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: var(--text-secondary);
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 500;
        border: none;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--gold-dark), var(--gold-primary)) !important;
        color: var(--navy) !important;
        font-weight: 700 !important;
    }

    .stButton>button {
        background: linear-gradient(135deg, var(--gold-dark), var(--gold-primary));
        color: var(--navy);
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 2rem;
        transition: all 0.3s;
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3);
    }

    .persona-card {
        background: linear-gradient(145deg, var(--navy-card), rgba(26, 39, 68, 0.9));
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(0, 212, 170, 0.2);
        text-align: center;
    }

    .persona-avatar {
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: linear-gradient(135deg, var(--gold-primary), var(--gold-dark));
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        margin: 0 auto 1rem;
    }

    .highlight-box {
        background: linear-gradient(135deg, rgba(212, 175, 55, 0.1), rgba(0, 212, 170, 0.05));
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }

    .stSidebar {
        background: linear-gradient(180deg, var(--navy), var(--navy-light)) !important;
    }

    .nav-item {
        padding: 0.8rem 1rem;
        margin: 4px 0;
        border-radius: 10px;
        cursor: pointer;
        transition: all 0.3s;
        color: var(--text-secondary);
    }

    .nav-item:hover, .nav-item.active {
        background: linear-gradient(135deg, rgba(212, 175, 55, 0.2), rgba(212, 175, 55, 0.05));
        color: var(--gold-primary);
        border-left: 3px solid var(--gold-primary);
    }

    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: var(--navy);
    }
    ::-webkit-scrollbar-thumb {
        background: var(--gold-dark);
        border-radius: 4px;
    }

    .footer {
        text-align: center;
        padding: 3rem 1rem;
        color: var(--text-secondary);
        border-top: 1px solid rgba(212, 175, 55, 0.2);
        margin-top: 4rem;
    }
</style>
"""
