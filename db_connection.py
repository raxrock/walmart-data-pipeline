import pandas as pd
import psycopg2
from config import DB_CONFIG

def get_db_connection():
    """Create and return a database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def load_grocery_sales():
    """Load grocery_sales data from PostgreSQL"""
    conn = get_db_connection()
    if conn is None:
        return None
    
    try:
        query = "SELECT * FROM grocery_sales"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        conn.close()
        return None

def test_connection():
    """Test database connection and show table info"""
    conn = get_db_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()
        
        # Test basic connection
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        print(f"PostgreSQL version: {version[0]}")
        
        # Check if grocery_sales table exists
        cursor.execute("""
            SELECT table_name FROM information_schema.tables 
            WHERE table_schema = 'public' AND table_name = 'grocery_sales'
        """)
        table_exists = cursor.fetchone()
        
        if table_exists:
            print("✓ grocery_sales table found")
            
            # Get table info
            cursor.execute("SELECT COUNT(*) FROM grocery_sales")
            count = cursor.fetchone()[0]
            print(f"✓ grocery_sales has {count} rows")
            
            # Show sample data
            cursor.execute("SELECT * FROM grocery_sales LIMIT 5")
            sample_data = cursor.fetchall()
            cursor.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'grocery_sales'")
            columns = [desc[0] for desc in cursor.fetchall()]
            
            print(f"✓ Columns: {columns}")
            print("✓ Sample data:")
            for row in sample_data:
                print(f"  {row}")
                
        else:
            print("✗ grocery_sales table not found")
            
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"Error testing connection: {e}")
        conn.close()
        return False

if __name__ == "__main__":
    test_connection()