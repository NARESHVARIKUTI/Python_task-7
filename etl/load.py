import mysql.connector

def connect_mysql_data():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="8333080717@Vnr",
        database="connecting_python"
    )

def load_summary_to_mysql(aggregated_df):

    conn = connect_mysql_data()
    cursor = conn.cursor()

    # Create table
    create_table_query = """
        CREATE TABLE IF NOT EXISTS customer_order_summary (
            id INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT NOT NULL,
            name VARCHAR(255),
            total_orders INT,
            total_amount DECIMAL(10,2),
            avg_amount DECIMAL(10,2)
        );
    """
    cursor.execute(create_table_query)
    conn.commit()

    # Insert rows
    insert_query = """
        INSERT INTO customer_order_summary
        (customer_id, name, total_orders, total_amount, avg_amount)
        VALUES (%s, %s, %s, %s, %s)
    """

    for _, row in aggregated_df.iterrows():
        data = (
            row["customer_id"],
            row["name"],
            int(row["total_orders"]),
            float(row["total_amount"]),
            float(row["avg_amount"])
        )
        cursor.execute(insert_query, data)

    conn.commit()
    conn.close()
    print("Table created and data inserted successfully!")
