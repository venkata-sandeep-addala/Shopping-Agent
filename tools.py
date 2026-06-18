import datetime
import sqlite3

from langchain.tools import tool


def get_connection():
    return sqlite3.connect("database/store.db")


@tool
def get_product_by_category(category: str):
    """Gets product details from database using category"""
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            query = "SELECT * from products where category=?"
            cursor.execute(query, (category,))

            return cursor.fetchall()

    except sqlite3.Error as error:
        return f"Database Error Occurred - {error}"


@tool
def get_product_rating(id: int):
    """Function that provides average rating of the product using product_id"""
    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            query = "SELECT AVG(rating) from reviews where product_id=?"
            cursor.execute(query, (id,))

            result = cursor.fetchall()

            return result

    except sqlite3.Error as error:
        return f"Database Error Occurred - {error}"


@tool
def place_order(
    product_id: int, product_name: str, product_price: float
):
    """Function that submits order using product_id, product_name, product_price & ordered_date"""

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            ordered_date = datetime.datetime.now()

            cursor.execute("SELECT id FROM orders ORDER BY id DESC LIMIT 1")

            result = cursor.fetchone()

            last_id = result[0] if result else 0
            new_id = last_id + 1

            query = "INSERT INTO orders VALUES (?,?,?,?,?)"
            cursor.execute(query, (new_id, product_id, product_name, product_price, ordered_date))

            return f"Order Placed Successfully, Order Id: {new_id}"

    except sqlite3.Error as error:
        return f"Database Error Occurred - {error}"
