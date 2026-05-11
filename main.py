import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime

# Import modularized components
from styles import MAIN_STYLE
from data import SECTORS, FREE_ZONE_VS_MAINLAND, TIMELINE_EVENTS, COST_OF_LIVING, PERSONAS
from charts import create_radar_chart, create_demographic_pie, create_salary_comparison, create_comparison_radar

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="Dubai Corporate Culture Explorer",
    page_icon="🇦🇪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom CSS
st.markdown(MAIN_STYLE, unsafe_allow_html=True)

# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================
with st.sidebar:
    st.markdown("<h2 style='text-align:center; color:#D4AF37; font-family:Playfair Display;'>🇦🇪 DUBAI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#A0AEC0; font-size:0.9rem;'>Corporate Culture Explorer</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    nav_options = [
        "🏠 Overview Dashboard",
        "🏢 Sector Explorer",
        "⚖️ Free Zone vs Mainland",
        "📈 Salary & Benefits",
        "📅 Evolution Timeline",
        "👤 Employee Personas",
        "🧭 Culture Compass",
        "📋 Practical Guide"
    ]

    if 'page' not in st.session_state:
        st.session_state.page = nav_options[0]

    for option in nav_options:
        is_active = st.session_state.page == option
        if st.button(option, key=f"nav_{option}", use_container_width=True):
            st.session_state.page = option
            st.rerun()

    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#A0AEC0; font-size:0.75rem; text-align:center;'>Data compiled from DIFC, MOHRE, DED, and sector reports 2025-2026</p>", unsafe_allow_html=True)

# =============================================================================
# MAIN CONTENT ROUTING
# =============================================================================

page = st.session_state.page

# ---------------------------------------------------------------------------
# OVERVIEW DASHBOARD
# ---------------------------------------------------------------------------
if page == "🏠 Overview Dashboard":
    st.markdown("<h1 class='hero-title'>Corporate Work Culture in Dubai</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>A Comprehensive Sector-by-Sector Analysis of the Middle East's Premier Business Hub</p>", unsafe_allow_html=True)

    # Key Metrics Row
    cols = st.columns(4)
    metrics = [
        ("131,000+", "Registered Businesses"),
        ("88%", "Expatriate Workforce"),
        ("160+", "Nationalities in DIFC"),
        ("0%", "Income Tax Rate")
    ]
    for col, (val, label) in zip(cols, metrics):
        with col:
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='metric-value'>{val}</div>
                    <div class='metric-label'>{label}</div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    # Two Column Layout
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("<h2>🌍 The Dubai Corporate Ecosystem</h2>", unsafe_allow_html=True)
        st.markdown("""
        <p style='color:#E8E8E8; line-height:1.8; font-size:1.05rem;'>
        Dubai has evolved into one of the world's most dynamic corporate hubs, blending traditional Arab and Islamic values 
        with cutting-edge global business practices. With over <b>131,000 registered businesses</b> and expatriates comprising 
        approximately <b>88% of the UAE's population</b>, the emirate's workplace culture is defined by extraordinary diversity, 
        rapid regulatory evolution, and distinct sectoral identities.
        </p>
        <p style='color:#E8E8E8; line-height:1.8; font-size:1.05rem;'>
        Success in Dubai requires understanding which rules are <span style='color:#D4AF37;'>universal</span> 
        (respect, hierarchy, relationship-building) and which are <span style='color:#00D4AA;'>sector-specific</span> 
        (safety in oil & gas, flexibility in tech, service intensity in hospitality).
        </p>
        """, unsafe_allow_html=True)

        st.markdown("<h3 style='margin-top:2rem;'>🕌 Universal Cultural Pillars</h3>", unsafe_allow_html=True)
        pillars = [
            ("📐 Hierarchy", "Deeply hierarchical society where age, seniority, and family connections influence positioning. Decision-making resides at the top."),
            ("🤝 Relationships", "Trust built through personal relationships rather than purely transactional competence. 15-30 min of small talk before business."),
            ("🗣️ Communication", "Indirect and context-rich, particularly with Arab and South Asian colleagues. Direct confrontation is generally avoided."),
            ("🕌 Religious Observance", "Prayer times observed, Friday holds religious significance, Ramadan brings 6-hour workdays."),
            ("👔 Dress Code", "Conservative business formal. Men in suits, women covering shoulders, chest, upper arms, and knees."),
            ("⏰ Working Hours", "Monday-Friday, 9am-5pm or 8am-6pm. 30 days annual leave, 90 days sick leave, 45 days maternity leave.")
        ]

        for title, desc in pillars:
            with st.expander(title):
                st.markdown(f"<p style='color:#E8E8E8;'>{desc}</p>", unsafe_allow_html=True)

    with col2:
        st.markdown("<h3>📊 Sector Overview Matrix</h3>", unsafe_allow_html=True)

        overview_data = []
        for sector, data in SECTORS.items():
            overview_data.append({
                "Sector": sector,
                "Hours": data['hours'],
                "Hierarchy": data['hierarchy'],
                "Pace": data['pace'],
                "Formality": data['formality']
            })

        df_overview = pd.DataFrame(overview_data)
        st.dataframe(df_overview, use_container_width=True, hide_index=True)

        st.markdown("<h3 style='margin-top:2rem;'>💡 Quick Insights</h3>", unsafe_allow_html=True)
        insights = [
            "🏆 <b>Highest Pay:</b> Finance & Energy sectors lead compensation",
            "🌴 <b>Best Work-Life:</b> Technology & Startups offer most flexibility",
            "🏗️ <b>Most Hierarchical:</b> Construction & Oil/Gas maintain rigid structures",
            "🌐 <b>Most Diverse:</b> Finance & Hospitality employ 160+ nationalities",
            "⚡ <b>Fastest Pace:</b> Technology sector operates at startup speed",
            "📋 <b>Most Formal:</b> Banking & Professional Services demand strict protocol"
        ]
        for insight in insights:
            st.markdown(f"<div class='highlight-box'><p style='margin:0; color:#E8E8E8;'>{insight}</p></div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# SECTOR EXPLORER
# ---------------------------------------------------------------------------
elif page == "🏢 Sector Explorer":
    st.markdown("<h1 class='hero-title'>Sector Explorer</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Deep-dive into each industry's unique culture, compensation, and characteristics</p>", unsafe_allow_html=True)

    # Sector Selection
    selected_sector = st.selectbox("Select a Sector to Explore", list(SECTORS.keys()), 
                                    format_func=lambda x: f"{SECTORS[x]['icon']} {x}")

    data = SECTORS[selected_sector]

    st.markdown(f"<div class='gold-line'></div>", unsafe_allow_html=True)

    # Header
    st.markdown(f"""
        <div style='text-align:center; margin:2rem 0;'>
            <div style='font-size:4rem; margin-bottom:1rem;'>{data['icon']}</div>
            <h1 style='color:{data['color']}; font-size:3rem; margin:0;'>{selected_sector}</h1>
            <p style='color:#A0AEC0; font-size:1.3rem; font-style:italic; margin-top:0.5rem;'>{data['tagline']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Top Stats Row
    cols = st.columns(4)
    stats = [
        ("⏰ Working Hours", data['hours'], data['hours_score']),
        ("📐 Hierarchy", data['hierarchy'], data['hierarchy_score']),
        ("👔 Formality", data['formality'], data['formality_score']),
        ("⚡ Pace", data['pace'], data['pace_score'])
    ]

    for col, (label, value, score) in zip(cols, stats):
        with col:
            bar_color = '#FF6B35' if score > 80 else '#D4AF37' if score > 50 else '#00D4AA'
            st.markdown(f"""
                <div class='metric-box'>
                    <div class='metric-label'>{label}</div>
                    <div style='font-size:1.1rem; color:#E8E8E8; margin:8px 0;'>{value}</div>
                    <div class='progress-bar-custom'>
                        <div class='progress-bar-fill' style='width:{score}%; background:{bar_color};'></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    # Main Content Tabs
    tabs = st.tabs(["📋 Overview", "💰 Compensation", "👥 Culture & People", "📈 Trends & Analysis"])

    with tabs[0]:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("<h3>🏢 Environment</h3>", unsafe_allow_html=True)
            st.markdown(f"<p style='color:#E8E8E8; line-height:1.8;'>{data['environment']}</p>", unsafe_allow_html=True)

            st.markdown("<h3>🎯 Decision Making</h3>", unsafe_allow_html=True)
            st.markdown(f"<p style='color:#E8E8E8; line-height:1.8;'>{data['decision_making']}</p>", unsafe_allow_html=True)

            st.markdown("<h3>💬 Communication Style</h3>", unsafe_allow_html=True)
            st.markdown(f"<p style='color:#E8E8E8; line-height:1.8;'>{data['communication']}</p>", unsafe_allow_html=True)

            st.markdown("<h3>👔 Dress Code</h3>", unsafe_allow_html=True)
            st.markdown(f"<p style='color:#E8E8E8; line-height:1.8;'>{data['dress_code']}</p>", unsafe_allow_html=True)

        with col2:
            st.markdown("<h3>🏛️ Key Employers</h3>", unsafe_allow_html=True)
            for company in data['key_companies']:
                st.markdown(f"<span class='tag'>{company}</span>", unsafe_allow_html=True)

            st.markdown("<h3 style='margin-top:1.5rem;'>🏷️ Operating In</h3>", unsafe_allow_html=True)
            for zone in data['free_zones']:
                st.markdown(f"<span class='tag' style='border-color:#00D4AA; color:#00D4AA;'>{zone}</span>", unsafe_allow_html=True)

            st.markdown("<h3 style='margin-top:1.5rem;'>🎁 Key Benefits</h3>", unsafe_allow_html=True)
            for benefit in data['benefits']:
                st.markdown(f"<div style='color:#E8E8E8; font-size:0.9rem; margin:4px 0;'>✦ {benefit}</div>", unsafe_allow_html=True)

    with tabs[1]:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown("<h3>💵 Salary Ranges (Monthly AED)</h3>", unsafe_allow_html=True)
            salary_data = {
                "Level": ["Entry", "Mid", "Senior"],
                "Range": [data['salary_entry'], data['salary_mid'], data['salary_senior']]
            }
            df_sal = pd.DataFrame(salary_data)
            st.dataframe(df_sal, use_container_width=True, hide_index=True)

            st.markdown("<h3 style='margin-top:1.5rem;'>✅ Pros</h3>", unsafe_allow_html=True)
            for pro in data['pros']:
                st.markdown(f"<div class='highlight-box' style='border-color:rgba(0,212,170,0.3);'><p style='margin:0; color:#00D4AA;'>▲ {pro}</p></div>", unsafe_allow_html=True)

        with col2:
            st.markdown("<h3>📊 Culture Radar</h3>", unsafe_allow_html=True)
            fig = create_radar_chart(data, selected_sector)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("<h3 style='margin-top:1rem;'>⚠️ Challenges</h3>", unsafe_allow_html=True)
            for con in data['cons']:
                st.markdown(f"<div class='highlight-box' style='border-color:rgba(255,107,157,0.3);'><p style='margin:0; color:#FF6B9D;'>▼ {con}</p></div>", unsafe_allow_html=True)

    with tabs[2]:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.markdown("<h3>🌍 Workforce Demographics</h3>", unsafe_allow_html=True)
            fig = create_demographic_pie(data['demographics'], data['color'])
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("<h3>📏 Culture Scores</h3>", unsafe_allow_html=True)
            scores = [
                ("Work-Life Balance", data['worklife_score'], '#00D4AA'),
                ("Innovation Index", data['innovation_score'], '#00D4FF'),
                ("Diversity Score", data['diversity_score'], '#D4AF37')
            ]
            for label, score, color in scores:
                st.markdown(f"""
                    <div style='margin:12px 0;'>
                        <div style='display:flex; justify-content:space-between; color:#E8E8E8; font-size:0.95rem;'>
                            <span>{label}</span>
                            <span style='color:{color}; font-weight:700;'>{score}/100</span>
                        </div>
                        <div class='progress-bar-custom'>
                            <div class='progress-bar-fill' style='width:{score}%; background:{color};'></div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)

    with tabs[3]:
        st.markdown("<h3>📈 Emerging Trends</h3>", unsafe_allow_html=True)
        cols = st.columns(2)
        for i, trend in enumerate(data['trends']):
            with cols[i % 2]:
                st.markdown(f"""
                    <div class='sector-card' style='margin-bottom:1rem;'>
                        <div style='color:{data['color']}; font-size:1.5rem; margin-bottom:0.5rem;'>0{i+1}</div>
                        <p style='color:#E8E8E8; margin:0;'>{trend}</p>
                    </div>
                """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# FREE ZONE VS MAINLAND
# ---------------------------------------------------------------------------
elif page == "⚖️ Free Zone vs Mainland":
    st.markdown("<h1 class='hero-title'>Free Zone vs Mainland</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Dubai's dual economic structure creates distinctly different workplace ecosystems</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("<h3>📊 Comparative Analysis</h3>", unsafe_allow_html=True)

        comparison_df = pd.DataFrame({
            "Dimension": FREE_ZONE_VS_MAINLAND['dimension'],
            "Mainland": FREE_ZONE_VS_MAINLAND['mainland'],
            "Free Zone": FREE_ZONE_VS_MAINLAND['free_zone']
        })

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Dimension": st.column_config.TextColumn("Dimension", width="medium"),
                "Mainland": st.column_config.TextColumn("🏛️ Mainland", width="large"),
                "Free Zone": st.column_config.TextColumn("🏝️ Free Zone", width="large")
            }
        )

    with col2:
        st.markdown("<h3>🎯 Score Comparison</h3>", unsafe_allow_html=True)
        fig = create_comparison_radar()
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    st.markdown("<h3>💡 Key Cultural Implications</h3>", unsafe_allow_html=True)

    implications = [
        ("🏛️ Mainland Firms", "More formal, locally-integrated cultures with greater Arabic language presence and government relationship requirements. Emiratization quotas create unique team dynamics. Full federal compliance including WPS and mandatory audits."),
        ("🏝️ Free Zone Companies", "Operate as 'international bubbles' where Western business norms predominate. English-dominated environments. Streamlined visa and setup processes attract startups and multinationals. Local cultural fluency less critical for daily operations.")
    ]

    cols = st.columns(2)
    for col, (title, desc) in zip(cols, implications):
        with col:
            st.markdown(f"""
                <div class='detail-panel'>
                    <h3 style='color:#D4AF37;'>{title}</h3>
                    <p style='color:#E8E8E8; line-height:1.8;'>{desc}</p>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<h3 style='margin-top:2rem;'>🏢 Major Free Zones by Sector</h3>", unsafe_allow_html=True)

    fz_data = [
        ("DIFC", "Finance & Banking", "Common law, DFSA regulator, 5,000+ companies"),
        ("Dubai Internet City", "Technology", "Tech giants, startups, innovation hub"),
        ("Dubai Silicon Oasis", "Technology/Industry", "Mixed tech and industrial, integrated living"),
        ("JAFZA", "Logistics/Trade", "World's largest free zone, port access"),
        ("DMCC", "Commodities/Trade", "Gold, diamonds, coffee trading hub"),
        ("Dubai Healthcare City", "Healthcare", "Specialized medical regulatory framework"),
        ("Dubai South", "Aviation/Logistics", "Al Maktoum Airport proximity"),
        ("Dubai Media City", "Media/Creative", "Broadcasting, publishing, digital media")
    ]

    cols = st.columns(4)
    for i, (fz, sector, desc) in enumerate(fz_data):
        with cols[i % 4]:
            st.markdown(f"""
                <div class='sector-card' style='height:180px;'>
                    <h4 style='color:#D4AF37; margin:0;'>{fz}</h4>
                    <p style='color:#00D4AA; font-size:0.85rem; margin:4px 0;'>{sector}</p>
                    <p style='color:#A0AEC0; font-size:0.8rem;'>{desc}</p>
                </div>
            """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# SALARY & BENEFITS
# ---------------------------------------------------------------------------
elif page == "📈 Salary & Benefits":
    st.markdown("<h1 class='hero-title'>Compensation Landscape</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Tax-free income, comprehensive packages, and sector benchmarks</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("<h3>📊 Salary Comparison by Sector & Level</h3>", unsafe_allow_html=True)
        fig = create_salary_comparison()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("<h3>💰 Cost of Living (Monthly AED)</h3>", unsafe_allow_html=True)
        df_cost = pd.DataFrame(COST_OF_LIVING)
        fig_cost = px.bar(df_cost, x='cost_aed', y='category', orientation='h',
                          color='cost_aed', color_continuous_scale=['#1A2744', '#D4AF37'],
                          labels={'cost_aed': 'AED', 'category': ''})
        fig_cost.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(17,29,50,0.5)',
            font=dict(color='#E8E8E8'), height=500,
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)', tickfont=dict(size=10)),
            coloraxis_showscale=False, margin=dict(l=150, r=20, t=20, b=40)
        )
        st.plotly_chart(fig_cost, use_container_width=True)

    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    st.markdown("<h3>🎁 Standard Expatriate Benefits Package</h3>", unsafe_allow_html=True)

    benefits_grid = [
        ("🏠 Housing Allowance", "Typically 20-30% of base salary or company-provided accommodation"),
        ("✈️ Annual Flight Ticket", "One round-trip economy ticket to home country per year"),
        ("🏥 Health Insurance", "Comprehensive private coverage for employee + dependents"),
        ("📚 Schooling Allowance", "AED 20,000-60,000 annually per child for international schools"),
        ("💰 End-of-Service Gratuity", "21 days salary/year for first 5 years, 30 days thereafter"),
        ("🚗 Transportation", "Company car or monthly allowance (AED 1,500-5,000)"),
        ("📱 Utilities", "Phone and internet reimbursement for senior roles"),
        ("🎉 Performance Bonus", "1-6 months salary depending on sector and performance")
    ]

    cols = st.columns(4)
    for i, (title, desc) in enumerate(benefits_grid):
        with cols[i % 4]:
            st.markdown(f"""
                <div class='sector-card' style='height:160px;'>
                    <div style='font-size:1.5rem; margin-bottom:0.5rem;'>{title.split(' ')[0]}</div>
                    <h4 style='color:#D4AF37; margin:0; font-size:0.95rem;'>{' '.join(title.split(' ')[1:])}</h4>
                    <p style='color:#A0AEC0; font-size:0.8rem; margin-top:8px;'>{desc}</p>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<h3 style='margin-top:2rem;'>📋 Compensation by Sector Detail</h3>", unsafe_allow_html=True)

    salary_detail_data = []
    for sector, data in SECTORS.items():
        salary_detail_data.append({
            "Sector": sector,
            "Entry (AED)": data['salary_entry'],
            "Mid (AED)": data['salary_mid'],
            "Senior (AED)": data['salary_senior'],
            "Key Benefit": data['benefits'][0]
        })

    df_salary_detail = pd.DataFrame(salary_detail_data)
    st.dataframe(df_salary_detail, use_container_width=True, hide_index=True)

# ---------------------------------------------------------------------------
# EVOLUTION TIMELINE
# ---------------------------------------------------------------------------
elif page == "📅 Evolution Timeline":
    st.markdown("<h1 class='hero-title'>Corporate Evolution</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>From oil dependency to global innovation hub: Dubai's corporate transformation</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 3])

    with col1:
        st.markdown("<h3>📊 Key Metrics Over Time</h3>", unsafe_allow_html=True)

        years = [1971, 1985, 2000, 2010, 2020, 2026]
        gdp = [1.5, 15, 38, 82, 105, 140]
        expat_pct = [25, 45, 70, 82, 88, 88]
        free_zones = [0, 1, 5, 15, 30, 45]

        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(x=years, y=gdp, name='GDP (Billion USD)', marker_color='#D4AF37', opacity=0.7), secondary_y=False)
        fig.add_trace(go.Scatter(x=years, y=expat_pct, name='Expat %', mode='lines+markers', line=dict(color='#00D4AA', width=3), marker=dict(size=10)), secondary_y=True)
        fig.add_trace(go.Scatter(x=years, y=[z*2 for z in free_zones], name='Free Zones (x2)', mode='lines+markers', line=dict(color='#FF6B9D', width=3, dash='dot'), marker=dict(size=8)), secondary_y=True)

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(17,29,50,0.5)',
            font=dict(color='#E8E8E8'), height=500,
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5, font=dict(color='#E8E8E8')),
            margin=dict(l=50, r=50, t=80, b=40)
        )
        fig.update_yaxes(title_text="GDP (Billions USD)", secondary_y=False, gridcolor='rgba(255,255,255,0.1)')
        fig.update_yaxes(title_text="Percentage / Count", secondary_y=True, gridcolor='rgba(255,255,255,0.1)')
        fig.update_xaxes(gridcolor='rgba(255,255,255,0.1)')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("<h3>📅 Historical Milestones</h3>", unsafe_allow_html=True)
        for event in TIMELINE_EVENTS:
            st.markdown(f"""
                <div class='timeline-item'>
                    <h4 style='color:#D4AF37; margin:0;'>{event['year']} — {event['title']}</h4>
                    <p style='color:#E8E8E8; margin:4px 0; font-size:0.95rem;'>{event['desc']}</p>
                </div>
            """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# EMPLOYEE PERSONAS
# ---------------------------------------------------------------------------
elif page == "👤 Employee Personas":
    st.markdown("<h1 class='hero-title'>Employee Personas</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Real-world profiles navigating Dubai's corporate landscape</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    cols = st.columns(len(PERSONAS))
    for col, persona in zip(cols, PERSONAS):
        with col:
            st.markdown(f"""
                <div class='persona-card'>
                    <div class='persona-avatar'>{persona['name'][0]}</div>
                    <h4 style='color:#D4AF37; margin:0;'>{persona['name']}</h4>
                    <p style='color:#00D4AA; font-size:0.85rem; margin:4px 0;'>{persona['role']}</p>
                    <p style='color:#A0AEC0; font-size:0.8rem;'>{persona['sector']}</p>
                    <div style='border-top:1px solid rgba(255,255,255,0.1); margin:12px 0; padding-top:12px;'>
                        <p style='color:#E8E8E8; font-size:0.8rem; margin:2px 0;'><b>Nationality:</b> {persona['nationality']}</p>
                        <p style='color:#E8E8E8; font-size:0.8rem; margin:2px 0;'><b>Salary:</b> {persona['salary']}</p>
                        <p style='color:#E8E8E8; font-size:0.8rem; margin:2px 0;'><b>Visa:</b> {persona['visa']}</p>
                    </div>
                    <div style='background:rgba(255,107,157,0.1); border-radius:8px; padding:8px; margin-top:8px;'>
                        <p style='color:#FF6B9D; font-size:0.75rem; margin:0;'><b>Challenge:</b> {persona['challenge']}</p>
                    </div>
                    <div style='background:rgba(0,212,170,0.1); border-radius:8px; padding:8px; margin-top:8px;'>
                        <p style='color:#00D4AA; font-size:0.75rem; margin:0;'><b>Tip:</b> {persona['tip']}</p>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    st.markdown("<h3>🎯 Generational Dynamics in Dubai Workplaces</h3>", unsafe_allow_html=True)

    gen_data = [
        ("Baby Boomers (1946-1964)", "Value stability, loyalty, and face-to-face communication. Often in senior leadership or advisory roles. Prefer formal hierarchies and structured processes."),
        ("Generation X (1965-1980)", "Balance-oriented, independent workers. Bridge traditional and modern approaches. Often middle management, skeptical of excessive change."),
        ("Millennials (1981-1996)", "Purpose-driven, feedback-seeking, tech-savvy. Form the bulk of Dubai's professional workforce. Value work-life balance and rapid career progression."),
        ("Generation Z (1997-2012)", "Digital natives expecting rapid advancement, flexible schedules, and digital-first communication. Entering workforce with high expectations for autonomy.")
    ]

    for gen, desc in gen_data:
        with st.expander(gen):
            st.markdown(f"<p style='color:#E8E8E8;'>{desc}</p>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# CULTURE COMPASS
# ---------------------------------------------------------------------------
elif page == "🧭 Culture Compass":
    st.markdown("<h1 class='hero-title'>Culture Compass</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Interactive assessment to find your ideal Dubai sector match</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    st.markdown("<h3>🎯 Answer these questions to discover your best-fit sector</h3>", unsafe_allow_html=True)

    q1 = st.slider("How important is work-life balance to you? (1 = Not important, 10 = Critical)", 1, 10, 5, key="q1")
    q2 = st.slider("How do you feel about hierarchy? (1 = Love flat structures, 10 = Prefer clear chains of command)", 1, 10, 5, key="q2")
    q3 = st.slider("What's your ideal work pace? (1 = Steady & predictable, 10 = Fast & intense)", 1, 10, 5, key="q3")
    q4 = st.slider("How much does compensation matter? (1 = Passion over pay, 10 = Maximize earnings)", 1, 10, 5, key="q4")
    q5 = st.slider("How important is innovation/creativity? (1 = Process-focused, 10 = Innovation-driven)", 1, 10, 5, key="q5")
    q6 = st.slider("Formality preference? (1 = Casual & relaxed, 10 = Strictly formal)", 1, 10, 5, key="q6")

    if st.button("🔮 Reveal My Sector Match", use_container_width=True):
        # Calculate match scores
        matches = {}
        for sector, data in SECTORS.items():
            score = 0
            score += 10 - abs(q1 - data['worklife_score']/10)  # Work-life
            score += 10 - abs(q2 - data['hierarchy_score']/10)  # Hierarchy
            score += 10 - abs(q3 - data['pace_score']/10)  # Pace
            score += 10 - abs(q4 - 8 if 'Finance' in sector or 'Oil' in sector else 5)/2  # Comp proxy
            score += 10 - abs(q5 - data['innovation_score']/10)  # Innovation
            score += 10 - abs(q6 - data['formality_score']/10)  # Formality
            matches[sector] = score

        sorted_matches = sorted(matches.items(), key=lambda x: x[1], reverse=True)
        top_sector = sorted_matches[0][0]
        top_data = SECTORS[top_sector]

        st.markdown(f"<div class='gold-line'></div>", unsafe_allow_html=True)
        st.markdown(f"""
            <div style='text-align:center; padding:2rem; background:linear-gradient(145deg, #111D32, #1A2744); border-radius:20px; border:2px solid {top_data['color']};'>
                <div style='font-size:4rem;'>{top_data['icon']}</div>
                <h2 style='color:{top_data['color']}; margin:0.5rem 0;'>Your Best Match: {top_sector}</h2>
                <p style='color:#A0AEC0; font-size:1.2rem; font-style:italic;'>{top_data['tagline']}</p>
                <div style='margin-top:1.5rem;'>
                    <span class='tag'>Match Score: {sorted_matches[0][1]:.1f}/60</span>
                    <span class='tag'>Avg Salary: {top_data['salary_mid']}</span>
                    <span class='tag'>Hours: {top_data['hours']}</span>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("<h3 style='margin-top:2rem;'>📊 Full Ranking</h3>", unsafe_allow_html=True)

        ranking_data = []
        for sector, score in sorted_matches:
            ranking_data.append({
                "Rank": sorted_matches.index((sector, score)) + 1,
                "Sector": f"{SECTORS[sector]['icon']} {sector}",
                "Match Score": f"{score:.1f}/60",
                "Salary Range": SECTORS[sector]['salary_mid']
            })

        df_rank = pd.DataFrame(ranking_data)
        st.dataframe(df_rank, use_container_width=True, hide_index=True)

        # Show radar comparison
        st.markdown("<h3 style='margin-top:2rem;'>🎯 Your Preferences vs Sector Profile</h3>", unsafe_allow_html=True)

        categories = ['Work-Life', 'Hierarchy', 'Pace', 'Compensation', 'Innovation', 'Formality']
        user_vals = [q1*10, q2*10, q3*10, q4*10, q5*10, q6*10]
        sector_vals = [top_data['worklife_score'], top_data['hierarchy_score'], top_data['pace_score'], 
                       85, top_data['innovation_score'], top_data['formality_score']]

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=user_vals + [user_vals[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor='rgba(0, 212, 170, 0.2)',
            line=dict(color='#00D4AA', width=2),
            name='Your Preferences'
        ))
        fig.add_trace(go.Scatterpolar(
            r=sector_vals + [sector_vals[0]],
            theta=categories + [categories[0]],
            fill='toself',
            fillcolor=f"rgba{tuple(int(top_data['color'].lstrip('#')[i:i+2], 16) for i in (0, 2, 4)) + (0.2,)}",
            line=dict(color=top_data['color'], width=2),
            name=top_sector
        ))

        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=10, color='#A0AEC0')),
                       angularaxis=dict(tickfont=dict(size=11, color='#E8E8E8')), bgcolor='rgba(17, 29, 50, 0.8)'),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            legend=dict(orientation='h', yanchor='bottom', y=-0.1, xanchor='center', x=0.5, font=dict(color='#E8E8E8')),
            margin=dict(l=40, r=40, t=30, b=40), height=450
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------------------------
# PRACTICAL GUIDE
# ---------------------------------------------------------------------------
elif page == "📋 Practical Guide":
    st.markdown("<h1 class='hero-title'>Practical Guide</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>Essential knowledge for navigating Dubai's corporate world</p>", unsafe_allow_html=True)
    st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

    guide_tabs = st.tabs(["📜 Regulations", "🛂 Visas", "💡 Cultural Tips", "⚠️ Challenges"])

    with guide_tabs[0]:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<h3>📜 Key Labor Laws (2022 Onward)</h3>", unsafe_allow_html=True)
            regulations = [
                ("Fixed-Term Contracts", "All employment contracts must be fixed-term (max 3 years, renewable). Unlimited contracts abolished."),
                ("Working Hours", "8 hours/day, 48 hours/week max. Ramadan: 6 hours/day. Friday is official weekend day."),
                ("Leave Entitlements", "30 days annual leave, 90 days sick leave (15 full pay, 15 half pay, 30 unpaid), 45 days maternity leave."),
                ("End-of-Service", "21 days salary/year for first 5 years. 30 days salary/year thereafter. Pro-rated for partial years."),
                ("Dispute Claims", "Employees can file claims up to 2 years after employment ends. New labor courts expedite resolution."),
                ("Emiratization", "Mandatory for mainland firms with 20+ employees in 14 sectors. Minimum 2 Emiratis. AED 108,000 fine for non-compliance."),
                ("WPS Compliance", "Wage Protection System mandatory. Salaries must be paid through approved banks. Delays trigger penalties."),
                ("Notice Period", "30-90 days depending on contract. During probation: 14 days notice."),
                ("Non-Compete", "Allowed up to 2 years post-employment if geographically and professionally limited."),
                ("Gratuity Cap", "Total gratuity cannot exceed 2 years' total remuneration."),
                ("Overtime", "125% of normal rate for extra hours. 150% for night work (10pm-4am)."),
                ("Safety", "Employers must provide safe working environment, PPE, and training. HSE non-negotiable in industrial sectors.")
            ]
            for title, desc in regulations:
                with st.expander(title):
                    st.markdown(f"<p style='color:#E8E8E8;'>{desc}</p>", unsafe_allow_html=True)

        with col2:
            st.markdown("<h3>📅 2026 Regulatory Updates</h3>", unsafe_allow_html=True)
            st.markdown("""
                <div class='detail-panel'>
                    <h4 style='color:#D4AF37;'>AI Detection of Fake Emiratization</h4>
                    <p style='color:#E8E8E8;'>Authorities now use artificial intelligence to detect companies hiring UAE nationals purely for quota compliance without real work assignments.</p>
                </div>
                <div class='detail-panel'>
                    <h4 style='color:#D4AF37;'>Corporate Tax Implementation</h4>
                    <p style='color:#E8E8E8;'>9% tax on profits exceeding AED 375,000. Free zone companies enjoy 0% on qualifying income if substance requirements met.</p>
                </div>
                <div class='detail-panel'>
                    <h4 style='color:#D4AF37;'>Skills-Based Hiring Mandate</h4>
                    <p style='color:#E8E8E8;'>Government pushes for verified micro-credentials over degree requirements, particularly in tech and finance sectors.</p>
                </div>
                <div class='detail-panel'>
                    <h4 style='color:#D4AF37;'>Right to Disconnect</h4>
                    <p style='color:#E8E8E8;'>Emerging policy discussions around employee right to ignore work communications outside contracted hours.</p>
                </div>
            """, unsafe_allow_html=True)

    with guide_tabs[1]:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<h3>🛂 Visa Types</h3>", unsafe_allow_html=True)
            visas = [
                ("Employment Visa", "Sponsored by employer. Tied to specific company. Grace period of 30-180 days if employment ends."),
                ("Green Visa", "5-year renewable. For skilled workers (min AED 15,000 salary), freelancers, self-employed. No sponsor needed."),
                ("Golden Visa", "10-year renewable. For investors, entrepreneurs, exceptional talents, scientists, professionals."),
                ("Freelance Permit", "Issued by specific free zones (Dubai Internet City, DIFC, etc.). Allows independent contracting."),
                ("Remote Work Visa", "1-year visa for employees of overseas companies working remotely from Dubai."),
                ("Investor Visa", "For property investors (min AED 750,000 property value) or business investors."),
                ("Student Visa", "For enrolled students. Part-time work permitted with university approval."),
                ("Dependent Visa", "For family members of primary visa holders. Sponsorship requirements apply.")
            ]
            for title, desc in visas:
                with st.expander(title):
                    st.markdown(f"<p style='color:#E8E8E8;'>{desc}</p>", unsafe_allow_html=True)

        with col2:
            st.markdown("<h3>📋 Visa Process Tips</h3>", unsafe_allow_html=True)
            st.markdown("""
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>1.</b> Medical fitness test is mandatory (blood test + chest X-ray)</p>
                </div>
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>2.</b> Emirates ID application runs parallel to visa stamping</p>
                </div>
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>3.</b> Health insurance is mandatory before visa issuance</p>
                </div>
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>4.</b> Degree certificates may need UAE attestation</p>
                </div>
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>5.</b> Grace period after cancellation: typically 30 days</p>
                </div>
                <div class='highlight-box'>
                    <p style='color:#E8E8E8; margin:0;'><b>6.</b> Free zone visas processed faster (5-15 days vs 30+ mainland)</p>
                </div>
            """, unsafe_allow_html=True)

    with guide_tabs[2]:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<h3>🤝 Do's</h3>", unsafe_allow_html=True)
            dos = [
                "Accept coffee/tea when offered - refusing is impolite",
                "Use right hand for handshakes and giving/receiving items",
                "Dress conservatively - cover shoulders, knees, and chest",
                "Learn basic Arabic greetings (Marhaba, Shukran, Ma'a salama)",
                "Be punctual for meetings (though Emirati counterparts may be flexible)",
                "Show respect during Ramadan - no eating/drinking in public during daylight",
                "Build personal relationships before discussing business",
                "Address people by their titles (Dr., Engineer, Sheikh)",
                "Accept that decisions may take time - patience is valued",
                "Show interest in family and well-being (without being intrusive)"
            ]
            for item in dos:
                st.markdown(f"<div class='highlight-box' style='border-color:rgba(0,212,170,0.3);'><p style='margin:0; color:#00D4AA;'>✓ {item}</p></div>", unsafe_allow_html=True)

        with col2:
            st.markdown("<h3>🚫 Don'ts</h3>", unsafe_allow_html=True)
            donts = [
                "Don't schedule meetings on Friday mornings (prayer time)",
                "Don't use left hand for eating or passing documents",
                "Don't show soles of feet when sitting (cross legs at knee)",
                "Don't discuss sensitive topics (politics, religion, Israel-Palestine)",
                "Don't rush decision-making processes",
                "Don't openly criticize colleagues or superiors in meetings",
                "Don't assume Western directness is always appreciated",
                "Don't ignore hierarchy - defer to senior person in room",
                "Don't wear revealing clothing even at after-work events",
                "Don't consume alcohol in professional contexts unless host initiates"
            ]
            for item in donts:
                st.markdown(f"<div class='highlight-box' style='border-color:rgba(255,107,157,0.3);'><p style='margin:0; color:#FF6B9D;'>✗ {item}</p></div>", unsafe_allow_html=True)

    with guide_tabs[3]:
        st.markdown("<h3>⚠️ Common Challenges for Expatriates</h3>", unsafe_allow_html=True)

        challenges = [
            ("💰 Cost of Living", "While salaries are tax-free, Dubai and Abu Dhabi rank among the world's most expensive cities. Housing (30-40% of income), schooling (AED 30K-100K/year), and healthcare can offset tax advantages."),
            ("🛂 Visa Dependency", "Residency permits tie directly to employment. Losing a job triggers a limited grace period (30-180 days) to find new sponsorship or exit. Creates inherent job insecurity despite high salaries."),
            ("🌍 Cultural Integration", "Adjusting to hierarchical decision-making, indirect communication, and relationship-first business culture requires 6-12 months minimum. Many expats remain in 'international bubble'."),
            ("👨‍👩‍👧 Family Separation", "Rotation schedules in oil/gas, long hours in finance, and shift work in hospitality strain family relationships. Many expats leave spouses/children in home countries."),
            ("📈 Career Ceiling", "Senior leadership roles often reserved for Emiratis or long-tenured Western executives. South Asian professionals particularly face glass ceilings despite technical competence."),
            ("🏠 Housing Market Volatility", "Rents fluctuate significantly. Recent increases of 20-30% in prime areas have squeezed disposable incomes. Employer housing allowances often don't keep pace."),
            ("💔 Social Isolation", "Transient population means friendships are temporary. High turnover in hospitality and construction creates unstable social networks."),
            ("⚖️ Legal Complexity", "Navigating between civil law (mainland), common law (DIFC), and Sharia influences creates confusion. Contract disputes can be expensive and time-consuming."),
            ("🌡️ Climate Adaptation", "Summer temperatures exceeding 50°C (122°F) limit outdoor activity for 4-5 months. Affects mental health and lifestyle quality."),
            ("📚 Education Costs", "International school fees range from AED 20,000 to 120,000 annually per child. Waiting lists for top schools can be 2+ years.")
        ]

        cols = st.columns(2)
        for i, (title, desc) in enumerate(challenges):
            with cols[i % 2]:
                with st.expander(title):
                    st.markdown(f"<p style='color:#E8E8E8; line-height:1.8;'>{desc}</p>", unsafe_allow_html=True)

# =============================================================================
# FOOTER
# =============================================================================
st.markdown("""
    <div class='footer'>
        <p style='color:#D4AF37; font-size:1.2rem; font-family:Playfair Display;'>Dubai Corporate Culture Explorer</p>
        <p style='color:#A0AEC0; font-size:0.9rem;'>Comprehensive analysis based on DIFC reports, MOHRE regulations, DED data, and sector research 2025-2026</p>
        <p style='color:#A0AEC0; font-size:0.8rem; margin-top:1rem;'>Built with Streamlit | Data for informational purposes only</p>
    </div>
""", unsafe_allow_html=True)