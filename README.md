# 🏪 Walmart Data Pipeline & Analytics Dashboard

A comprehensive ETL pipeline and interactive dashboard for analyzing Walmart grocery sales data with dynamic performance insights and economic indicators.

## 📋 Overview

This project combines robust data processing with interactive visualization to provide actionable insights into Walmart store performance, department analysis, and economic impact assessment. The system features dynamic performance evaluation that adapts messaging based on actual sales metrics.

## ✨ Key Features

### 🔄 ETL Pipeline
- **Extract**: Load data from PostgreSQL database and Parquet files
- **Transform**: Clean, merge, and process data with advanced validation
- **Load**: Generate optimized datasets for analysis and visualization
- **Monitor**: Automated data validation and pipeline health checks

### 📊 Interactive Dashboard
- **Dynamic Performance Analysis**: Adaptive insights based on sales performance
- **Real-time Metrics**: Live calculation of KPIs and business indicators  
- **Economic Context**: Integration of unemployment and CPI data
- **Department Analytics**: Comprehensive departmental performance tracking
- **Holiday Analysis**: Seasonal performance evaluation

### 📈 Advanced Visualizations
- Monthly sales trends with economic overlays
- Department performance comparisons
- Holiday vs non-holiday sales analysis
- Economic indicator correlations
- Store performance heatmaps

## 🎯 Performance Metrics & Evaluation

The dashboard uses intelligent performance thresholds to dynamically adjust analysis content:

### Performance Categories
- **Excellent** (>$20,000 avg weekly sales): 🏆 Outstanding performance indicators
- **Good** ($15,000-$20,000): 👍 Solid performance with positive outlook
- **Fair** ($10,000-$15,000): ⚠️ Room for improvement messaging
- **Poor** (<$10,000): ❌ Requires immediate attention alerts

### Key Metrics Explained

#### 📊 Store Performance Analysis
![Store Performance Dashboard](visualizations/store_performance.png)

**Top Department Analysis**
- Identifies highest-performing department by total sales
- Calculates department's percentage of total store revenue
- Dynamic messaging based on overall store performance level
- Performance indicators: Revenue concentration and departmental efficiency

**Holiday Performance Impact**
- Compares average sales during holiday vs non-holiday periods
- Calculates percentage boost or decline during holiday seasons
- Seasonal responsiveness evaluation
- Consumer behavior insights during promotional periods

#### 📈 Economic Context Integration
![Economic Indicators Analysis](visualizations/economic_indicators.png)

**Unemployment Rate Impact**
- Correlates local unemployment rates with sales performance
- Evaluates store resilience during economic challenges
- Market positioning assessment under varying economic conditions

**Consumer Price Index (CPI) Analysis**
- Tracks relationship between inflation and sales volumes
- Price sensitivity analysis for different product categories
- Economic environment classification (favorable/moderate/challenging)

#### 🏬 Department Performance Analytics
![Department Analysis](visualizations/department_analysis.png)

**Revenue Distribution**
- Top 15 departments by total sales volume
- Average sales performance ranking
- Department efficiency metrics
- Sales concentration analysis

**Performance Insights**
- Revenue diversification assessment
- Department-wise growth opportunities
- Cross-departmental performance comparison

#### 📅 Monthly Sales Trends
![Monthly Sales Trend](visualizations/monthly_sales_trend.png)

**Seasonal Patterns**
- Month-over-month sales progression
- Seasonal demand identification
- Growth trend analysis
- Peak and valley period identification

#### 🔥 Correlation Analysis
![Correlation Heatmap](visualizations/correlation_heatmap.png)

**Variable Relationships**
- Statistical correlations between economic indicators and sales
- Multi-factor analysis of performance drivers
- Predictive indicator identification

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Install dependencies using conda
conda env update --file environment.yml --name base

# Activate environment (if using separate environment)
conda activate walmart-pipeline
```

### 2. Database Configuration
 
```bash
# Configure database connection
cp .env.example .env
nano .env  # Add your PostgreSQL credentials (Download the Data Files here https://1drv.ms/f/c/296c423058362afa/Emtyj9ZaNg9GhraXFaL3JoQBoNtoR3YtSyjw_-cdvD57-Q?e=sgjJa3)
```

### 3. Run the Pipeline
```bash
# Execute complete ETL pipeline
python pipeline.py
```

### 4. Launch Dashboard
```bash
# Start interactive dashboard
streamlit run walmart_dashboard.py
```

### 5. Generate Visualizations
```bash
# Create static visualizations
python visualizations.py
```

## 📊 Dashboard Features

### Interactive Controls
- **Key Metrics Toggle**: Show/hide primary KPI dashboard
- **Performance Charts**: Enable/disable visualization panels  
- **Performance Insights**: Toggle dynamic analysis content
- **Detailed Statistics**: Expandable comprehensive metrics

### Dynamic Content Adaptation
The dashboard intelligently adapts its messaging based on performance:

**Excellent Performance Example:**
- "Department X excels with outstanding performance"
- "Demonstrates excellent seasonal responsiveness" 
- "Delivering exceptional results"

**Poor Performance Example:**
- "Shows concerning performance levels"
- "Reveals concerning lack of holiday sales boost"
- "Requiring immediate attention"

## 📁 Data Sources & Schema

### PostgreSQL Database (`grocery_sales`)
| Column | Type | Description |
|--------|------|-------------|
| `index` | Integer | Unique row identifier |
| `Store_ID` | Integer | Store location identifier |
| `Date` | Date | Week of sales data |
| `Dept` | Integer | Department number |
| `Weekly_Sales` | Float | Sales volume for store/dept/week |

### Parquet File (`extra_data.parquet`)
| Column | Type | Description |
|--------|------|-------------|
| `IsHoliday` | Boolean | Holiday week indicator (1/0) |
| `Temperature` | Float | Weekly average temperature |
| `Fuel_Price` | Float | Regional fuel cost |
| `CPI` | Float | Consumer Price Index |
| `Unemployment` | Float | Regional unemployment rate |
| `MarkDown1-4` | Float | Promotional discount amounts |
| `Size` | Integer | Store square footage |
| `Type` | String | Store format type |

## 📈 Output Datasets

### `clean_data.csv` - Master Dataset
Comprehensive cleaned dataset containing:
- Store and department identifiers
- Temporal data (month extraction)
- Sales performance metrics
- Economic indicators
- Holiday classifications

### `agg_data.csv` - Monthly Aggregations
Time-series aggregated data for trend analysis:
- Monthly average sales
- Seasonal pattern identification
- Growth rate calculations

## 🏗️ Project Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   PostgreSQL    │    │   Parquet File   │    │   Config/Env   │
│  grocery_sales  │    │  extra_data.py   │    │   Variables     │
└─────────┬───────┘    └─────────┬────────┘    └─────────┬───────┘
          │                      │                       │
          └──────────────────────┼───────────────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │     ETL Pipeline        │
                    │    (pipeline.py)        │
                    └────────────┬────────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              ▼                  ▼                  ▼
    ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
    │  Interactive    │ │     Static      │ │     Data        │
    │   Dashboard     │ │ Visualizations  │ │   Validation    │
    │ (streamlit app) │ │ (matplotlib/    │ │   & Export      │
    │                 │ │  seaborn plots) │ │                 │
    └─────────────────┘ └─────────────────┘ └─────────────────┘
```

## 🎨 Visualization Gallery

The system generates comprehensive visualizations automatically:

### 📊 Dashboard Screenshots
*Interactive Streamlit dashboard with dynamic performance insights*

### 📈 Performance Analysis
- **Store Performance**: Top performing departments and sales distribution
- **Holiday Impact**: Seasonal sales analysis and holiday boost calculations
- **Economic Correlation**: CPI and unemployment impact on sales

### 📅 Trend Analysis  
- **Monthly Sales**: Time-series analysis with growth indicators
- **Department Comparison**: Cross-departmental performance metrics
- **Correlation Matrix**: Statistical relationships between variables

## ⚙️ Configuration Options

### Performance Thresholds (Customizable)
```python
# Dashboard performance evaluation thresholds
EXCELLENT_THRESHOLD = 20000  # Weekly sales average
GOOD_THRESHOLD = 15000       # Weekly sales average  
POOR_THRESHOLD = 10000       # Weekly sales average

# Holiday performance evaluation
STRONG_HOLIDAY_BOOST = 10    # Percentage increase
MODEST_HOLIDAY_BOOST = 0     # Baseline comparison
```

### Economic Indicators
```python
# Economic environment classification
LOW_UNEMPLOYMENT = 5.0       # Favorable conditions
MODERATE_UNEMPLOYMENT = 8.0  # Moderate conditions
# Above 8.0% = Challenging conditions
```

## 🔧 Advanced Usage

### Custom Analysis
```bash
# Run specific pipeline components
python -c "from pipeline import WalmartPipeline; p = WalmartPipeline(); p.extract_data()"

# Generate specific visualizations
python -c "from visualizations import WalmartDataVisualizer; v = WalmartDataVisualizer(); v.create_store_performance_chart()"
```

### Dashboard Customization
```bash
# Launch with custom configuration
export STREAMLIT_SERVER_PORT=8502
streamlit run walmart_dashboard.py --server.port 8502
```

## 📝 Error Handling & Monitoring

### Pipeline Validation
- Database connection verification
- Data integrity checks
- File format validation
- Missing value detection
- Outlier identification

### Dashboard Health Checks
- Data freshness validation
- Performance metric calculation
- Error state handling
- Graceful fallback displays

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Make changes with comprehensive testing
4. Update documentation and README
5. Submit pull request with detailed description

### Code Standards
- Follow PEP 8 style guidelines
- Include comprehensive docstrings
- Add unit tests for new features
- Update visualization examples

## 📜 License

This project is developed for educational and analytical purposes. Please ensure compliance with data privacy regulations when using with production data.

---

**Generated with advanced ETL pipeline and interactive analytics** | **Last Updated**: ${new Date().toISOString().split('T')[0]}