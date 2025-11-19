import mysql.connector
import pandas as pd

def extract_mysql_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="8333080717@Vnr",
        database="connecting_python"
    )

    query1 = "SELECT * FROM order_data;"
    df1 = pd.read_sql(query1, conn)

    query2 = "SELECT * FROM us_customer_data ;"
    df2 = pd.read_sql(query2, conn)  
    conn.close()
    return df1, df2

print(extract_mysql_data())