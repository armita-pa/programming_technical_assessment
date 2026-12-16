import sqlite3

def get_customer_spend():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Join Customers, Orders, and Order_Items to calculate 
    # total spend (price * quantity) per Customer Name.
    query = """
    -- WRITE YOUR SQL HERE
       select c.name, sum(oi.price * quantity)
       from Customers c
       inner join Orders o
       on c.customer_id = o.customer_id
       inner join Order_Items oi
       on oi.order_id = o.order_id
       group by c.name
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()

    print(results)

    return results


get_customer_spend()