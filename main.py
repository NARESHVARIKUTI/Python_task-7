from etl.extract import extract_mysql_data
from etl.transform import transfrom_customer_order_data, aggregate_customer_orders
from etl.load import load_summary_to_mysql

# STEP 1: Extract
order_df, customer_df = extract_mysql_data()

# STEP 2: Transform + Merge
clean_order_df, clean_customer_df, final_df = transfrom_customer_order_data(order_df, customer_df)

# STEP 3: Aggregate
aggregated_df = aggregate_customer_orders(final_df)

# STEP 4: Load
load_summary_to_mysql(aggregated_df)

print("ETL Pipeline executed successfully!")
