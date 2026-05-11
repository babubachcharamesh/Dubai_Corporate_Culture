# charts.py

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from data import SECTORS, FREE_ZONE_VS_MAINLAND

def create_radar_chart(sector_data, sector_name):
    categories = ['Work-Life Balance', 'Innovation', 'Diversity', 'Hierarchy (Low=Good)', 'Formality (Low=Good)', 'Compensation']
    values = [
        sector_data['worklife_score'],
        sector_data['innovation_score'],
        sector_data['diversity_score'],
        100 - sector_data['hierarchy_score'],
        100 - sector_data['formality_score'],
        85  # Normalized compensation score
    ]
    values += values[:1]

    # Helper to convert hex to rgba
    hex_color = sector_data['color'].lstrip('#')
    r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    fig = go.Figure(data=go.Scatterpolar(
        r=values,
        theta=categories + [categories[0]],
        fill='toself',
        fillcolor=f"rgba({r}, {g}, {b}, 0.3)",
        line=dict(color=sector_data['color'], width=3),
        name=sector_name
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=10, color='#A0AEC0')),
            angularaxis=dict(tickfont=dict(size=11, color='#E8E8E8')),
            bgcolor='rgba(17, 29, 50, 0.8)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        margin=dict(l=40, r=40, t=30, b=30),
        height=400
    )
    return fig

def create_demographic_pie(demographics, color):
    labels = list(demographics.keys())
    values = list(demographics.values())
    colors = ['#D4AF37', '#00D4AA', '#FF6B9D', '#00D4FF', '#9B5DE5']

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.55,
        marker=dict(colors=colors, line=dict(color='#0A1628', width=2)),
        textinfo='label+percent',
        textfont=dict(size=11, color='#E8E8E8'),
        hovertemplate='<b>%{label}</b><br>%{percent}<extra></extra>'
    )])

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20),
        height=350,
        annotations=[dict(text='DEMO<br>GRAPHICS', x=0.5, y=0.5, font_size=14, font_color='#D4AF37', showarrow=False)]
    )
    return fig

def create_salary_comparison():
    sectors = list(SECTORS.keys())
    # Use numeric values and divide by 1000 for 'Thousands' unit
    entry = [SECTORS[s]['salary_entry_val'] / 1000 for s in sectors]
    mid = [SECTORS[s]['salary_mid_val'] / 1000 for s in sectors]
    senior = [SECTORS[s]['salary_senior_val'] / 1000 for s in sectors]

    fig = go.Figure()
    fig.add_trace(go.Bar(name='Entry Level', x=sectors, y=entry, marker_color='#F4E4BC', text=entry, textposition='auto'))
    fig.add_trace(go.Bar(name='Mid Level', x=sectors, y=mid, marker_color='#D4AF37', text=mid, textposition='auto'))
    fig.add_trace(go.Bar(name='Senior Level', x=sectors, y=senior, marker_color='#AA8C2C', text=senior, textposition='auto'))

    fig.update_layout(
        barmode='group',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(17, 29, 50, 0.5)',
        font=dict(color='#E8E8E8'),
        xaxis=dict(tickangle=-30, tickfont=dict(size=10)),
        yaxis=dict(title='AED (Thousands)', gridcolor='rgba(255,255,255,0.1)'),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5, font=dict(color='#E8E8E8')),
        margin=dict(l=50, r=20, t=80, b=100),
        height=500
    )
    return fig

def create_comparison_radar():
    dimensions = FREE_ZONE_VS_MAINLAND['dimension']
    mainland = FREE_ZONE_VS_MAINLAND['mainland_score']
    free_zone = FREE_ZONE_VS_MAINLAND['free_zone_score']

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=mainland + [mainland[0]],
        theta=dimensions + [dimensions[0]],
        fill='toself',
        fillcolor='rgba(244, 162, 97, 0.2)',
        line=dict(color='#F4A261', width=2),
        name='Mainland'
    ))
    fig.add_trace(go.Scatterpolar(
        r=free_zone + [free_zone[0]],
        theta=dimensions + [dimensions[0]],
        fill='toself',
        fillcolor='rgba(0, 212, 170, 0.2)',
        line=dict(color='#00D4AA', width=2),
        name='Free Zone'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=9, color='#A0AEC0')),
            angularaxis=dict(tickfont=dict(size=10, color='#E8E8E8')),
            bgcolor='rgba(17, 29, 50, 0.8)'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation='h', yanchor='bottom', y=-0.15, xanchor='center', x=0.5, font=dict(color='#E8E8E8')),
        margin=dict(l=60, r=60, t=40, b=60),
        height=550
    )
    return fig
