#!/usr/bin/env python3
"""
Walmart Data Pipeline Dashboard
===============================

Interactive Streamlit dashboard for analyzing Walmart store performance
and key business metrics from the data pipeline.

Run with: streamlit run walmart_dashboard.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import os
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="Walmart Pipeline Dashboard",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .insight-box {
        background-color: transparent;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #17a2b8;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the data files."""
    try:
        clean_data = pd.read_csv("data/clean_data.csv")
        agg_data = pd.read_csv("data/agg_data.csv")
        return clean_data, agg_data, True
    except FileNotFoundError:
        return None, None, False

def display_key_metrics(clean_data):
    """Display key business metrics in a grid layout."""
    col1, col2, col3, col4 = st.columns(4)
    
    total_sales = clean_data['Weekly_Sales'].sum()
    avg_sales = clean_data['Weekly_Sales'].mean()
    unique_depts = clean_data['Dept'].nunique()
    total_records = len(clean_data)
    
    with col1:
        st.metric(
            label="Total Sales",
            value=f"${total_sales:,.2f}",
            delta=f"{total_records} records"
        )
    
    with col2:
        st.metric(
            label="Average Weekly Sales",
            value=f"${avg_sales:,.2f}",
            delta=f"±${clean_data['Weekly_Sales'].std():,.0f}"
        )
    
    with col3:
        st.metric(
            label="Active Departments",
            value=f"{unique_depts}",
            delta="All operational"
        )
    
    with col4:
        holiday_boost = clean_data[clean_data['IsHoliday']==1]['Weekly_Sales'].mean() / clean_data[clean_data['IsHoliday']==0]['Weekly_Sales'].mean()
        st.metric(
            label="Holiday Sales Boost",
            value=f"{holiday_boost:.2f}x",
            delta="vs non-holiday"
        )

def create_department_performance_chart(clean_data):
    """Create interactive department performance visualization."""
    dept_performance = clean_data.groupby('Dept').agg({
        'Weekly_Sales': ['sum', 'mean', 'count']
    }).round(2)
    dept_performance.columns = ['Total_Sales', 'Avg_Sales', 'Records']
    dept_performance = dept_performance.sort_values('Total_Sales', ascending=False)
    
    # Top 15 departments
    top_depts = dept_performance.head(15)
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Top 15 Departments by Total Sales', 'Average Sales Performance'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Total sales bar chart
    fig.add_trace(
        go.Bar(
            x=[f"Dept {i}" for i in top_depts.index],
            y=top_depts['Total_Sales'],
            name="Total Sales",
            marker_color='steelblue',
            text=[f"${x:,.0f}" for x in top_depts['Total_Sales']],
            textposition='outside'
        ),
        row=1, col=1
    )
    
    # Average sales bar chart
    fig.add_trace(
        go.Bar(
            x=[f"Dept {i}" for i in top_depts.index],
            y=top_depts['Avg_Sales'],
            name="Average Sales",
            marker_color='coral',
            text=[f"${x:,.0f}" for x in top_depts['Avg_Sales']],
            textposition='outside'
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        height=500,
        showlegend=False,
        title_text="Department Performance Analysis"
    )
    
    fig.update_xaxes(tickangle=45)
    
    return fig

def create_sales_distribution_chart(clean_data):
    """Create sales distribution visualization."""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Sales Distribution', 'Holiday vs Non-Holiday', 'Sales by CPI', 'Monthly Sales Trend'),
        specs=[[{"secondary_y": False}, {"secondary_y": False}],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # Sales distribution histogram
    fig.add_trace(
        go.Histogram(
            x=clean_data['Weekly_Sales'],
            nbinsx=30,
            name="Sales Distribution",
            marker_color='lightblue'
        ),
        row=1, col=1
    )
    
    # Holiday vs Non-Holiday box plot
    holiday_data = clean_data[clean_data['IsHoliday'] == 1]['Weekly_Sales']
    non_holiday_data = clean_data[clean_data['IsHoliday'] == 0]['Weekly_Sales']
    
    fig.add_trace(
        go.Box(y=non_holiday_data, name="Non-Holiday", marker_color='lightblue'),
        row=1, col=2
    )
    fig.add_trace(
        go.Box(y=holiday_data, name="Holiday", marker_color='salmon'),
        row=1, col=2
    )
    
    # Sales vs CPI scatter
    fig.add_trace(
        go.Scatter(
            x=clean_data['CPI'],
            y=clean_data['Weekly_Sales'],
            mode='markers',
            name="CPI vs Sales",
            marker=dict(color='green', opacity=0.6)
        ),
        row=2, col=1
    )
    
    # Monthly trend (using available data)
    monthly_avg = clean_data.groupby('Month')['Weekly_Sales'].mean()
    fig.add_trace(
        go.Scatter(
            x=monthly_avg.index,
            y=monthly_avg.values,
            mode='lines+markers',
            name="Monthly Trend",
            line=dict(color='purple', width=3),
            marker=dict(size=8)
        ),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=True)
    return fig

def display_performance_insights(clean_data):
    """Display key performance insights and analysis."""
    st.markdown("### 📊 Store Performance Analysis")
    
    # Calculate key insights
    total_sales = clean_data['Weekly_Sales'].sum()
    avg_sales = clean_data['Weekly_Sales'].mean()
    top_dept = clean_data.groupby('Dept')['Weekly_Sales'].sum().idxmax()
    top_dept_sales = clean_data.groupby('Dept')['Weekly_Sales'].sum().max()
    
    holiday_avg = clean_data[clean_data['IsHoliday']==1]['Weekly_Sales'].mean()
    non_holiday_avg = clean_data[clean_data['IsHoliday']==0]['Weekly_Sales'].mean()
    holiday_boost = (holiday_avg / non_holiday_avg - 1) * 100
    
    # Economic indicators
    avg_cpi = clean_data['CPI'].mean()
    avg_unemployment = clean_data['Unemployment'].mean()
    
    # Performance thresholds
    is_excellent = avg_sales > 20000
    is_good = avg_sales > 15000
    is_poor = avg_sales < 10000
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Dynamic department performance content
        dept_percentage = (top_dept_sales/total_sales)*100
        if is_excellent:
            dept_icon = "🏆"
            dept_desc = "excels with outstanding performance"
        elif is_good:
            dept_icon = "👍"
            dept_desc = "performs well with solid results"
        else:
            dept_icon = "⚠️"
            dept_desc = "shows concerning performance levels"
            
        st.markdown(f"""
        <div class="insight-box">
        <h4>{dept_icon} Top Department Analysis</h4>
        <p><strong>Department {top_dept}</strong> {dept_desc}, generating <strong>${top_dept_sales:,.2f}</strong> 
        and capturing <strong>{dept_percentage:.1f}%</strong> of total store revenue.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Dynamic holiday performance content
        if holiday_boost > 10:
            holiday_icon = "🎉"
            holiday_desc = "demonstrates excellent seasonal responsiveness"
        elif holiday_boost > 0:
            holiday_icon = "📈"
            holiday_desc = "shows positive but modest seasonal impact"
        else:
            holiday_icon = "📉"
            holiday_desc = "reveals concerning lack of holiday sales boost"
            
        st.markdown(f"""
        <div class="insight-box">
        <h4>{holiday_icon} Holiday Performance</h4>
        <p>Holiday periods {holiday_desc} with a <strong>{holiday_boost:+.1f}%</strong> change 
        (${holiday_avg:,.0f} vs ${non_holiday_avg:,.0f}).</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Dynamic economic context
        if avg_unemployment < 5:
            econ_desc = "favorable economic conditions with low unemployment"
        elif avg_unemployment < 8:
            econ_desc = "moderate economic environment"
        else:
            econ_desc = "challenging economic conditions with high unemployment"
            
        st.markdown(f"""
        <div class="insight-box">
        <h4>📈 Economic Context</h4>
        <p>Operating within {econ_desc} ({avg_unemployment:.1f}% unemployment, {avg_cpi:.1f} CPI), 
        {'maintaining competitive performance' if not is_poor else 'struggling to maintain market position'}.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Dynamic overall performance rating
        if is_excellent:
            performance_score = "Excellent"
            score_color = "#28a745"
            score_icon = "⭐"
            performance_desc = "delivering exceptional results"
        elif is_good:
            performance_score = "Good"
            score_color = "#ffc107"
            score_icon = "👍"
            performance_desc = "maintaining solid performance"
        elif is_poor:
            performance_score = "Poor"
            score_color = "#dc3545"
            score_icon = "❌"
            performance_desc = "requiring immediate attention"
        else:
            performance_score = "Fair"
            score_color = "#fd7e14"
            score_icon = "⚠️"
            performance_desc = "showing room for improvement"
        
        st.markdown(f"""
        <div class="insight-box">
        <h4>{score_icon} Overall Performance Rating</h4>
        <p>Store is <strong style="color: {score_color};">{performance_score}</strong>, {performance_desc} 
        with ${avg_sales:,.0f} average weekly sales across {clean_data['Dept'].nunique()} departments.</p>
        </div>
        """, unsafe_allow_html=True)

def display_detailed_metrics(clean_data):
    """Display detailed metrics in expandable sections."""
    with st.expander("📋 Detailed Statistics"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Sales Metrics**")
            st.write(f"Total Sales: ${clean_data['Weekly_Sales'].sum():,.2f}")
            st.write(f"Average Sales: ${clean_data['Weekly_Sales'].mean():,.2f}")
            st.write(f"Median Sales: ${clean_data['Weekly_Sales'].median():,.2f}")
            st.write(f"Max Sales: ${clean_data['Weekly_Sales'].max():,.2f}")
            st.write(f"Min Sales: ${clean_data['Weekly_Sales'].min():,.2f}")
        
        with col2:
            st.markdown("**Store Operations**")
            st.write(f"Total Records: {len(clean_data):,}")
            st.write(f"Unique Departments: {clean_data['Dept'].nunique()}")
            st.write(f"Holiday Records: {len(clean_data[clean_data['IsHoliday']==1])}")
            st.write(f"Non-Holiday Records: {len(clean_data[clean_data['IsHoliday']==0])}")
            st.write(f"Data Coverage: Month {int(clean_data['Month'].min())}")
        
        with col3:
            st.markdown("**Economic Environment**")
            st.write(f"Average CPI: {clean_data['CPI'].mean():.2f}")
            st.write(f"CPI Range: {clean_data['CPI'].min():.2f} - {clean_data['CPI'].max():.2f}")
            st.write(f"Unemployment Rate: {clean_data['Unemployment'].mean():.2f}%")
            st.write(f"Economic Stability: High" if clean_data['CPI'].std() < 1 else "Moderate")

def main():
    """Main dashboard function."""
    # Header
    st.markdown('<h1 class="main-header">🏪 Walmart Pipeline Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("### Comprehensive analysis of store performance and key business metrics")
    
    # Load data
    clean_data, agg_data, data_loaded = load_data()
    
    if not data_loaded:
        st.error("❌ **Data files not found!** Please ensure the pipeline has been run and data files exist in the `data/` directory.")
        st.info("Expected files: `data/clean_data.csv` and `data/agg_data.csv`")
        st.stop()
    
    # Sidebar
    st.sidebar.header("📊 Dashboard Controls")
    st.sidebar.markdown("---")
    
    # Data overview in sidebar
    st.sidebar.markdown("### 📈 Data Overview")
    st.sidebar.info(f"""
    **Records:** {len(clean_data):,}  
    **Departments:** {clean_data['Dept'].nunique()}  
    **Store:** {clean_data['Store_ID'].iloc[0]}  
    **Month:** {int(clean_data['Month'].iloc[0])}
    """)
    
    # Show/hide sections
    show_metrics = st.sidebar.checkbox("Show Key Metrics", value=True)
    show_charts = st.sidebar.checkbox("Show Performance Charts", value=True)
    show_insights = st.sidebar.checkbox("Show Performance Insights", value=True)
    show_details = st.sidebar.checkbox("Show Detailed Stats", value=False)
    
    # Main content
    if show_metrics:
        st.markdown("## 🎯 Key Performance Metrics")
        display_key_metrics(clean_data)
        st.markdown("---")
    
    if show_charts:
        st.markdown("## 📊 Performance Visualizations")
        
        # Department performance
        st.markdown("### Department Performance Analysis")
        dept_fig = create_department_performance_chart(clean_data)
        st.plotly_chart(dept_fig, use_container_width=True)
        
        # Sales distribution
        st.markdown("### Sales Distribution & Trends")
        dist_fig = create_sales_distribution_chart(clean_data)
        st.plotly_chart(dist_fig, use_container_width=True)
        
        st.markdown("---")
    
    if show_insights:
        display_performance_insights(clean_data)
        st.markdown("---")
    
    if show_details:
        display_detailed_metrics(clean_data)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9em;">
    🏪 Walmart Pipeline Dashboard | Generated on {date} | 
    <a href="https://streamlit.io" target="_blank">Powered by Streamlit</a>
    </div>
    """.format(date=datetime.now().strftime("%Y-%m-%d")), unsafe_allow_html=True)

if __name__ == "__main__":
    main()