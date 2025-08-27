#!/usr/bin/env python3
"""
Walmart Data Pipeline
====================

This pipeline processes grocery sales data from PostgreSQL and complementary data
from a Parquet file to create clean datasets for analysis.

The pipeline follows the ETL pattern:
1. Extract: Load data from PostgreSQL and Parquet file
2. Transform: Clean and merge data, extract month information
3. Load: Save clean data and aggregated monthly sales to CSV files

Author: Generated from Jupyter notebook analysis
"""

import pandas as pd
import os
import sys
from datetime import datetime
from db_connection import load_grocery_sales


class WalmartDataPipeline:
    """
    Main pipeline class for processing Walmart grocery sales data.
    """
    
    def __init__(self, extra_data_path="data/extra_data.parquet", 
                 output_dir="data"):
        """
        Initialize the pipeline with file paths.
        
        Args:
            extra_data_path (str): Path to the extra_data.parquet file
            output_dir (str): Directory to save output files
        """
        self.extra_data_path = extra_data_path
        self.output_dir = output_dir
        self.clean_data = None
        self.agg_data = None
        
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)
    
    def extract(self, store_data, extra_data_path):
        """
        Extract and merge data from PostgreSQL and Parquet file.
        
        Args:
            store_data (pd.DataFrame): Grocery sales data from PostgreSQL
            extra_data_path (str): Path to extra_data.parquet file
            
        Returns:
            pd.DataFrame: Merged dataset
        """
        print("📥 Extracting data...")
        
        try:
            # Load extra data from parquet file
            extra_df = pd.read_parquet(extra_data_path)
            print(f"✓ Loaded {len(extra_df)} records from {extra_data_path}")
            
            # Merge datasets on 'index' column
            merged_df = store_data.merge(extra_df, on="index")
            print(f"✓ Merged data: {merged_df.shape[0]} rows, {merged_df.shape[1]} columns")
            
            return merged_df
            
        except FileNotFoundError:
            print(f"❌ Error: File {extra_data_path} not found")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error during extraction: {e}")
            sys.exit(1)
    
    def transform(self, raw_data):
        """
        Transform the raw merged data into clean format.
        
        Args:
            raw_data (pd.DataFrame): Raw merged data
            
        Returns:
            pd.DataFrame: Cleaned and transformed data
        """
        print("🔄 Transforming data...")
        
        try:
            # Create a copy to avoid modifying original data
            data = raw_data.copy()
            
            # Convert Date column to datetime and extract month
            data['Date'] = pd.to_datetime(data['Date'])
            data['Month'] = data['Date'].dt.month
            
            # Select only the required columns
            required_columns = ['Store_ID', 'Month', 'Dept', 'IsHoliday', 
                              'Weekly_Sales', 'CPI', 'Unemployment']
            
            clean_data = data[required_columns].copy()
            
            # Handle missing values by dropping rows with NaN
            initial_rows = len(clean_data)
            clean_data = clean_data.dropna()
            dropped_rows = initial_rows - len(clean_data)
            
            if dropped_rows > 0:
                print(f"⚠️  Dropped {dropped_rows} rows with missing values")
            
            print(f"✓ Clean data: {clean_data.shape[0]} rows, {clean_data.shape[1]} columns")
            print(f"✓ Columns: {clean_data.columns.tolist()}")
            
            return clean_data
            
        except Exception as e:
            print(f"❌ Error during transformation: {e}")
            sys.exit(1)
    
    def avg_weekly_sales_per_month(self, clean_data):
        """
        Calculate average weekly sales per month.
        
        Args:
            clean_data (pd.DataFrame): Clean data
            
        Returns:
            pd.DataFrame: Aggregated monthly sales data
        """
        print("📊 Calculating monthly aggregations...")
        
        try:
            # Group by Month and calculate mean Weekly_Sales
            agg_data = clean_data.groupby('Month')['Weekly_Sales'].mean().reset_index()
            
            print(f"✓ Aggregated data: {len(agg_data)} months")
            print("📈 Monthly Sales Summary:")
            for _, row in agg_data.iterrows():
                print(f"   Month {int(row['Month'])}: ${row['Weekly_Sales']:,.2f}")
            
            return agg_data
            
        except Exception as e:
            print(f"❌ Error during aggregation: {e}")
            sys.exit(1)
    
    def load(self, full_data, full_data_file_path, agg_data, agg_data_file_path):
        """
        Load (save) the processed data to CSV files.
        
        Args:
            full_data (pd.DataFrame): Clean data to save
            full_data_file_path (str): Path for clean data CSV
            agg_data (pd.DataFrame): Aggregated data to save
            agg_data_file_path (str): Path for aggregated data CSV
        """
        print("💾 Loading data to files...")
        
        try:
            # Save the cleaned data to CSV
            full_data.to_csv(full_data_file_path, index=False)
            print(f"✓ Clean data saved to: {full_data_file_path}")
            
            # Save the aggregated data to CSV
            agg_data.to_csv(agg_data_file_path, index=False)
            print(f"✓ Aggregated data saved to: {agg_data_file_path}")
            P
        except Exception as e:
            print(f"❌ Error during loading: {e}")
            sys.exit(1)
    
    def validation(self, file_path):
        """
        Validate that the output files were created successfully.
        
        Args:
            file_path (str): Path to the file to validate
            
        Returns:
            bool: True if validation passes, False otherwise
        """
        try:
            # Try to read the file
            df = pd.read_csv(file_path)
            print(f"✅ File '{file_path}' validated successfully")
            print(f"   Shape: {df.shape}")
            print(f"   Columns: {df.columns.tolist()}")
            return True
            
        except FileNotFoundError:
            print(f"❌ File '{file_path}' not found")
            return False
        except Exception as e:
            print(f"❌ Error validating file '{file_path}': {e}")
            return False
    
    def run_pipeline(self):
        """
        Execute the complete data pipeline.
        """
        print("🚀 Starting Walmart Data Pipeline")
        print("=" * 50)
        start_time = datetime.now()
        
        # Step 1: Load grocery sales data from PostgreSQL
        print("1️⃣ Loading grocery sales data from PostgreSQL...")
        grocery_sales = load_grocery_sales()
        
        if grocery_sales is None:
            print("❌ Failed to load data from PostgreSQL")
            sys.exit(1)
        
        # Fix column names to match expected format
        grocery_sales.columns = ['index', 'Store_ID', 'Date', 'Dept', 'Weekly_Sales']
        print(f"✓ Loaded {len(grocery_sales)} records from PostgreSQL")
        
        # Step 2: Extract and merge data
        print("\n2️⃣ Extracting and merging data...")
        merged_df = self.extract(grocery_sales, self.extra_data_path)
        
        # Step 3: Transform data
        print("\n3️⃣ Transforming data...")
        self.clean_data = self.transform(merged_df)
        
        # Step 4: Calculate aggregations
        print("\n4️⃣ Calculating aggregations...")
        self.agg_data = self.avg_weekly_sales_per_month(self.clean_data)
        
        # Step 5: Save data
        print("\n5️⃣ Saving processed data...")
        clean_data_path = os.path.join(self.output_dir, "clean_data.csv")
        agg_data_path = os.path.join(self.output_dir, "agg_data.csv")
        
        self.load(self.clean_data, clean_data_path, self.agg_data, agg_data_path)
        
        # Step 6: Validate outputs
        print("\n6️⃣ Validating outputs...")
        clean_valid = self.validation(clean_data_path)
        agg_valid = self.validation(agg_data_path)
        
        # Pipeline summary
        end_time = datetime.now()
        duration = end_time - start_time
        
        print("\n" + "=" * 50)
        print("📋 PIPELINE SUMMARY")
        print("=" * 50)
        print(f"⏱️  Execution time: {duration}")
        print(f"📊 Records processed: {len(grocery_sales)}")
        print(f"🧹 Records after cleaning: {len(self.clean_data)}")
        print(f"📈 Monthly aggregations: {len(self.agg_data)}")
        print(f"✅ Files validation: {'PASSED' if clean_valid and agg_valid else 'FAILED'}")
        
        if clean_valid and agg_valid:
            print("🎉 Pipeline completed successfully!")
            return True
        else:
            print("❌ Pipeline completed with errors!")
            return False


def main():
    """
    Main function to run the pipeline.
    """
    # Initialize and run pipeline
    pipeline = WalmartDataPipeline()
    success = pipeline.run_pipeline()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()