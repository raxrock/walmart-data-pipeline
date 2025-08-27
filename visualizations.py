#!/usr/bin/env python3
"""
Walmart Data Pipeline Visualizations
====================================

This script creates comprehensive visualizations and analytical charts
for the Walmart grocery sales data processed by the pipeline.

Author: Generated for Walmart Pipeline Analysis
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class WalmartDataVisualizer:
    """
    Visualization class for Walmart grocery sales data analysis.
    """
    
    def __init__(self, clean_data_path="data/clean_data.csv", 
                 agg_data_path="data/agg_data.csv", 
                 output_dir="visualizations"):
        """
        Initialize the visualizer with data paths.
        
        Args:
            clean_data_path (str): Path to clean data CSV
            agg_data_path (str): Path to aggregated data CSV
            output_dir (str): Directory to save visualization files
        """
        self.clean_data_path = clean_data_path
        self.agg_data_path = agg_data_path
        self.output_dir = output_dir
        self.clean_data = None
        self.agg_data = None
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Load data
        self.load_data()
    
    def load_data(self):
        """Load the processed data files."""
        print("📊 Loading data for visualization...")
        
        try:
            self.clean_data = pd.read_csv(self.clean_data_path)
            self.agg_data = pd.read_csv(self.agg_data_path)
            print(f"✓ Loaded {len(self.clean_data)} records from clean data")
            print(f"✓ Loaded {len(self.agg_data)} monthly aggregations")
        except FileNotFoundError as e:
            print(f"❌ Error loading data: {e}")
            print("Please run the pipeline first to generate data files")
            return False
        return True
    
    def create_monthly_sales_chart(self):
        """Create monthly average sales line chart."""
        print("📈 Creating monthly sales trend chart...")
        
        plt.figure(figsize=(12, 6))
        
        # Sort by month for proper line chart
        monthly_data = self.agg_data.sort_values('Month')
        
        plt.plot(monthly_data['Month'], monthly_data['Weekly_Sales'], 
                marker='o', linewidth=3, markersize=8)
        plt.title('Average Weekly Sales by Month', fontsize=16, fontweight='bold')
        plt.xlabel('Month', fontsize=12)
        plt.ylabel('Average Weekly Sales ($)', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        # Format y-axis to show currency
        plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
        
        # Set month ticks
        plt.xticks(range(1, 13))
        
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/monthly_sales_trend.png", dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {self.output_dir}/monthly_sales_trend.png")
    
    def create_store_performance_chart(self):
        """Create store performance comparison chart."""
        print("🏪 Creating store performance chart...")
        
        # Calculate average sales per store
        store_performance = self.clean_data.groupby('Store_ID')['Weekly_Sales'].agg([
            'mean', 'sum', 'count'
        ]).round(2)
        store_performance.columns = ['Avg_Sales', 'Total_Sales', 'Records']
        store_performance = store_performance.sort_values('Total_Sales', ascending=False)
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
        
        # Top 10 stores by total sales
        top_stores = store_performance.head(10)
        bars1 = ax1.bar(range(len(top_stores)), top_stores['Total_Sales'], 
                       color='steelblue', alpha=0.8)
        ax1.set_title('Top 10 Stores by Total Sales', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Store Rank')
        ax1.set_ylabel('Total Sales ($)')
        ax1.set_xticks(range(len(top_stores)))
        ax1.set_xticklabels([f'Store {id}' for id in top_stores.index], rotation=45)
        
        # Add value labels on bars
        for i, bar in enumerate(bars1):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'${height:,.0f}', ha='center', va='bottom', fontsize=9)
        
        # Average sales distribution
        bars2 = ax2.bar(range(len(top_stores)), top_stores['Avg_Sales'], 
                       color='coral', alpha=0.8)
        ax2.set_title('Top 10 Stores by Average Weekly Sales', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Store Rank')
        ax2.set_ylabel('Average Weekly Sales ($)')
        ax2.set_xticks(range(len(top_stores)))
        ax2.set_xticklabels([f'Store {id}' for id in top_stores.index], rotation=45)
        
        # Add value labels on bars
        for i, bar in enumerate(bars2):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'${height:,.0f}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/store_performance.png", dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {self.output_dir}/store_performance.png")
    
    def create_department_analysis(self):
        """Create department sales analysis."""
        print("🏬 Creating department analysis charts...")
        
        # Department performance
        dept_performance = self.clean_data.groupby('Dept')['Weekly_Sales'].agg([
            'mean', 'sum', 'count'
        ]).round(2)
        dept_performance.columns = ['Avg_Sales', 'Total_Sales', 'Records']
        dept_performance = dept_performance.sort_values('Total_Sales', ascending=False)
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Top 15 departments by total sales
        top_depts = dept_performance.head(15)
        bars1 = ax1.barh(range(len(top_depts)), top_depts['Total_Sales'], color='green', alpha=0.7)
        ax1.set_title('Top 15 Departments by Total Sales', fontweight='bold')
        ax1.set_xlabel('Total Sales ($)')
        ax1.set_yticks(range(len(top_depts)))
        ax1.set_yticklabels([f'Dept {id}' for id in top_depts.index])
        ax1.invert_yaxis()
        
        # Top 15 departments by average sales
        top_avg_depts = dept_performance.sort_values('Avg_Sales', ascending=False).head(15)
        bars2 = ax2.barh(range(len(top_avg_depts)), top_avg_depts['Avg_Sales'], color='orange', alpha=0.7)
        ax2.set_title('Top 15 Departments by Average Sales', fontweight='bold')
        ax2.set_xlabel('Average Weekly Sales ($)')
        ax2.set_yticks(range(len(top_avg_depts)))
        ax2.set_yticklabels([f'Dept {id}' for id in top_avg_depts.index])
        ax2.invert_yaxis()
        
        # Sales distribution histogram
        ax3.hist(self.clean_data['Weekly_Sales'], bins=50, color='purple', alpha=0.7, edgecolor='black')
        ax3.set_title('Distribution of Weekly Sales', fontweight='bold')
        ax3.set_xlabel('Weekly Sales ($)')
        ax3.set_ylabel('Frequency')
        ax3.set_yscale('log')  # Log scale due to wide distribution
        
        # Box plot by month
        monthly_sales = []
        months = sorted(self.clean_data['Month'].unique())
        for month in months:
            monthly_sales.append(self.clean_data[self.clean_data['Month'] == month]['Weekly_Sales'])
        
        ax4.boxplot(monthly_sales, labels=[f'M{int(m)}' for m in months])
        ax4.set_title('Sales Distribution by Month (Box Plot)', fontweight='bold')
        ax4.set_xlabel('Month')
        ax4.set_ylabel('Weekly Sales ($)')
        ax4.set_yscale('log')
        
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/department_analysis.png", dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {self.output_dir}/department_analysis.png")
    
    def create_economic_indicators_analysis(self):
        """Create economic indicators analysis."""
        print("📊 Creating economic indicators analysis...")
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Sales vs CPI scatter plot
        sample_data = self.clean_data.sample(n=min(5000, len(self.clean_data)))  # Sample for performance
        scatter1 = ax1.scatter(sample_data['CPI'], sample_data['Weekly_Sales'], 
                              alpha=0.6, c='blue', s=20)
        ax1.set_title('Weekly Sales vs Consumer Price Index', fontweight='bold')
        ax1.set_xlabel('CPI')
        ax1.set_ylabel('Weekly Sales ($)')
        
        # Add correlation coefficient
        correlation_cpi = np.corrcoef(sample_data['CPI'], sample_data['Weekly_Sales'])[0, 1]
        ax1.text(0.05, 0.95, f'Correlation: {correlation_cpi:.3f}', 
                transform=ax1.transAxes, bbox=dict(boxstyle="round", facecolor='wheat'))
        
        # Sales vs Unemployment scatter plot
        scatter2 = ax2.scatter(sample_data['Unemployment'], sample_data['Weekly_Sales'], 
                              alpha=0.6, c='red', s=20)
        ax2.set_title('Weekly Sales vs Unemployment Rate', fontweight='bold')
        ax2.set_xlabel('Unemployment Rate (%)')
        ax2.set_ylabel('Weekly Sales ($)')
        
        # Add correlation coefficient
        correlation_unemp = np.corrcoef(sample_data['Unemployment'], sample_data['Weekly_Sales'])[0, 1]
        ax2.text(0.05, 0.95, f'Correlation: {correlation_unemp:.3f}', 
                transform=ax2.transAxes, bbox=dict(boxstyle="round", facecolor='wheat'))
        
        # Holiday vs Non-Holiday sales comparison
        holiday_sales = self.clean_data[self.clean_data['IsHoliday'] == 1]['Weekly_Sales']
        non_holiday_sales = self.clean_data[self.clean_data['IsHoliday'] == 0]['Weekly_Sales']
        
        ax3.hist([non_holiday_sales, holiday_sales], bins=30, alpha=0.7, 
                label=['Non-Holiday', 'Holiday'], color=['lightblue', 'salmon'])
        ax3.set_title('Sales Distribution: Holiday vs Non-Holiday', fontweight='bold')
        ax3.set_xlabel('Weekly Sales ($)')
        ax3.set_ylabel('Frequency')
        ax3.legend()
        ax3.set_yscale('log')
        
        # Average sales by holiday status
        holiday_avg = [non_holiday_sales.mean(), holiday_sales.mean()]
        holiday_labels = ['Non-Holiday', 'Holiday']
        bars4 = ax4.bar(holiday_labels, holiday_avg, color=['lightblue', 'salmon'], alpha=0.8)
        ax4.set_title('Average Weekly Sales: Holiday vs Non-Holiday', fontweight='bold')
        ax4.set_ylabel('Average Weekly Sales ($)')
        
        # Add value labels
        for i, bar in enumerate(bars4):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height,
                    f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/economic_indicators.png", dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {self.output_dir}/economic_indicators.png")
    
    def create_correlation_heatmap(self):
        """Create correlation heatmap for numerical variables."""
        print("🔥 Creating correlation heatmap...")
        
        # Select numerical columns
        numerical_cols = ['Store_ID', 'Month', 'Dept', 'IsHoliday', 'Weekly_Sales', 'CPI', 'Unemployment']
        correlation_data = self.clean_data[numerical_cols].corr()
        
        plt.figure(figsize=(10, 8))
        mask = np.triu(np.ones_like(correlation_data, dtype=bool))
        heatmap = sns.heatmap(correlation_data, mask=mask, annot=True, cmap='RdYlBu_r', 
                             center=0, square=True, fmt='.3f', cbar_kws={"shrink": .8})
        plt.title('Correlation Matrix of Key Variables', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/correlation_heatmap.png", dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ Saved: {self.output_dir}/correlation_heatmap.png")
    
    def generate_summary_statistics(self):
        """Generate and save summary statistics."""
        print("📋 Generating summary statistics...")
        
        # Basic statistics
        stats_summary = {
            'Dataset Overview': {
                'Total Records': len(self.clean_data),
                'Unique Stores': self.clean_data['Store_ID'].nunique(),
                'Unique Departments': self.clean_data['Dept'].nunique(),
                'Date Range (Months)': f"{int(self.clean_data['Month'].min())} - {int(self.clean_data['Month'].max())}",
                'Holiday Records': len(self.clean_data[self.clean_data['IsHoliday'] == 1]),
                'Non-Holiday Records': len(self.clean_data[self.clean_data['IsHoliday'] == 0])
            },
            'Sales Statistics': {
                'Total Sales': f"${self.clean_data['Weekly_Sales'].sum():,.2f}",
                'Average Weekly Sales': f"${self.clean_data['Weekly_Sales'].mean():,.2f}",
                'Median Weekly Sales': f"${self.clean_data['Weekly_Sales'].median():,.2f}",
                'Max Weekly Sales': f"${self.clean_data['Weekly_Sales'].max():,.2f}",
                'Min Weekly Sales': f"${self.clean_data['Weekly_Sales'].min():,.2f}",
                'Standard Deviation': f"${self.clean_data['Weekly_Sales'].std():,.2f}"
            },
            'Economic Indicators': {
                'Average CPI': f"{self.clean_data['CPI'].mean():.2f}",
                'CPI Range': f"{self.clean_data['CPI'].min():.2f} - {self.clean_data['CPI'].max():.2f}",
                'Average Unemployment': f"{self.clean_data['Unemployment'].mean():.2f}%",
                'Unemployment Range': f"{self.clean_data['Unemployment'].min():.2f}% - {self.clean_data['Unemployment'].max():.2f}%"
            }
        }
        
        # Top performing entities
        top_stores = self.clean_data.groupby('Store_ID')['Weekly_Sales'].sum().sort_values(ascending=False).head(5)
        top_depts = self.clean_data.groupby('Dept')['Weekly_Sales'].sum().sort_values(ascending=False).head(5)
        
        stats_summary['Top Performers'] = {
            'Top 5 Stores (by total sales)': {f"Store {store_id}": f"${sales:,.2f}" 
                                            for store_id, sales in top_stores.items()},
            'Top 5 Departments (by total sales)': {f"Dept {dept_id}": f"${sales:,.2f}" 
                                                  for dept_id, sales in top_depts.items()}
        }
        
        # Save to text file
        with open(f"{self.output_dir}/summary_statistics.txt", 'w') as f:
            f.write("WALMART DATA PIPELINE - SUMMARY STATISTICS\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            for category, stats in stats_summary.items():
                f.write(f"{category.upper()}\n")
                f.write("-" * len(category) + "\n")
                
                if isinstance(stats, dict) and any(isinstance(v, dict) for v in stats.values()):
                    # Handle nested dictionaries (like Top Performers)
                    for subcategory, substats in stats.items():
                        f.write(f"\n{subcategory}:\n")
                        if isinstance(substats, dict):
                            for key, value in substats.items():
                                f.write(f"  {key}: {value}\n")
                        else:
                            f.write(f"  {substats}\n")
                else:
                    # Handle regular key-value pairs
                    for key, value in stats.items():
                        f.write(f"{key}: {value}\n")
                f.write("\n")
        
        print(f"✓ Saved: {self.output_dir}/summary_statistics.txt")
    
    def create_all_visualizations(self):
        """Create all visualizations and analyses."""
        print("🎨 Starting comprehensive visualization generation...")
        print("=" * 60)
        
        start_time = datetime.now()
        
        # Create all visualizations
        self.create_monthly_sales_chart()
        self.create_store_performance_chart()
        self.create_department_analysis()
        self.create_economic_indicators_analysis()
        self.create_correlation_heatmap()
        self.generate_summary_statistics()
        
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("\n" + "=" * 60)
        print("🎉 VISUALIZATION GENERATION COMPLETE!")
        print("=" * 60)
        print(f"⏱️  Total time: {duration}")
        print(f"📁 Output directory: {self.output_dir}/")
        print("\nGenerated files:")
        print("  📈 monthly_sales_trend.png - Monthly sales trends")
        print("  🏪 store_performance.png - Store performance comparison")
        print("  🏬 department_analysis.png - Department analysis charts")
        print("  📊 economic_indicators.png - Economic indicators analysis")
        print("  🔥 correlation_heatmap.png - Variable correlation matrix")
        print("  📋 summary_statistics.txt - Comprehensive statistics summary")


def main():
    """Main function to run all visualizations."""
    visualizer = WalmartDataVisualizer()
    visualizer.create_all_visualizations()


if __name__ == "__main__":
    main()