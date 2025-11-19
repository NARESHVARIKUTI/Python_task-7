import pandas as pd
import re

def transfrom_customer_order_data(order_data, us_customer_data):

    order_data["order_date"] = pd.to_datetime(order_data["order_date"], errors='coerce')

    order_data["order_amount"] = pd.to_numeric(order_data["order_amount"], errors='coerce')

    order_data=order_data.dropna(subset="order_amount")

    us_customer_data=us_customer_data.drop_duplicates(subset="customer_id", keep="first")

    us_customer_data["name"]=us_customer_data["name"].astype(str).str.strip().str.title().str.replace(
        r'^(mr|mrs|ms|miss|dr|smt|prof|shri)\.? ', '', case=False, regex=True
    )

    us_customer_data["email"]= us_customer_data.apply(
        lambda row: f"{row['name'].lower().str.replace(' ', '')}@gmail.com"
        if pd.isna(row["email"]) else row["email"].lower(),
        axis=1
    )

    us_customer_data["phone"]=us_customer_data["phone"].astype(str).str.replace(r"[A-Za-z]", '', regex=True).str.replace(r"\d", "", regex=True)

    us_customer_data["phone"]=us_customer_data.apply(
        lambda row: "0000000000" if pd.isna(row["phone"]) else row["phone"],
        axis=1
    )

    us_customer_data["phone"]=us_customer_data.apply(
        lambda row: f"({row['phone'][:3]}) {row['phone'][3:6]}-{row['phone'][6:10]}"
        if len(row["phone"]) >= 10 else row["phone"],
        axis=1
    )

    us_customer_data["registration_date"]= pd.to_datetime(us_customer_data["registration_date"], errors='coerce')
    
    final_df = pd.merge(order_data, us_customer_data,  on="customer_id", how="left")

    return order_data, us_customer_data, final_df

    # ---------- AGGREGATION ----------
def aggregate_customer_orders(final_df):

    aggregated_df = final_df.groupby(["customer_id", "name"]).agg(
        total_orders=("order_id", "count"),
        total_amount=("order_amount", "sum"),
        avg_amount=("order_amount", "mean")
    ).reset_index()

    return aggregated_df


  



    



