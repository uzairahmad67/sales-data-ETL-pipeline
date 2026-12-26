
import mysql.connector

def load_data(df):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="$",
        database="sales_db"
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id INT,
            customer VARCHAR(100),
            product VARCHAR(100),
            price DECIMAL(10,2),
            quantity INT,
            total_revenue DECIMAL(12,2)
        )
    """)

    # Clear old records before loading new data
    cursor.execute("DELETE FROM sales")

    sql = """
        INSERT INTO sales
        (order_id, customer, product, price, quantity, total_revenue)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    data = list(df.itertuples(index=False, name=None))

    cursor.executemany(sql, data)

    conn.commit()

    print("Data loaded successfully into MySQL!")

    cursor.close()
    conn.close()
