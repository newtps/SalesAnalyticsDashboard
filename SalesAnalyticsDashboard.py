import streamlit as st
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt

# Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'TEJAL123',
    'database': 'coffee_shop'
}

# Sample data (25 rows)
SAMPLE_DATA = [
    ('01-03-2024', 'card', 38.7, 'Latte'),
    ('01-03-2024', 'card', 38.7, 'Hot Chocolate'),
    ('01-03-2024', 'card', 28.9, 'Americano'),
    ('01-03-2024', 'card', 38.7, 'Latte'),
    ('01-03-2024', 'card', 33.8, 'Americano with Milk'),
    ('02-03-2024', 'card', 28.9, 'Americano'),
    ('02-03-2024', 'cash', 40.0, 'Latte'),
    ('02-03-2024', 'card', 33.8, 'Americano with Milk'),
    ('02-03-2024', 'card', 33.8, 'Americano with Milk'),
    ('02-03-2024', 'card', 28.9, 'Americano'),
    ('03-03-2024', 'cash', 40.0, 'Latte'),
    ('03-03-2024', 'card', 38.7, 'Latte'),
    ('03-03-2024', 'card', 28.9, 'Cortado'),
    ('03-03-2024', 'card', 38.7, 'Hot Chocolate'),
    ('03-03-2024', 'card', 38.7, 'Cocoa'),
    ('04-03-2024', 'card', 38.7, 'Latte'),
    ('04-03-2024', 'card', 38.7, 'Latte'),
    ('04-03-2024', 'card', 24.0, 'Espresso'),
    ('05-03-2024', 'card', 38.7, 'Latte'),
    ('05-03-2024', 'card', 38.7, 'Hot Chocolate'),
    ('05-03-2024', 'card', 38.7, 'Cocoa'),
    ('06-03-2024', 'cash', 35.0, 'Americano with Milk'),
    ('06-03-2024', 'card', 38.7, 'Cappuccino'),
    ('07-03-2024', 'cash', 40.0, 'Latte'),
    ('07-03-2024', 'card', 38.7, 'Hot Chocolate')
]


class CoffeeDashboard:
    def __init__(self):
        self.setup_page()

    def setup_page(self):
        st.set_page_config(page_title="Coffee Dashboard", page_icon="☕")
        st.title("☕ Coffee Shop Dashboard")

    def get_connection(self):
        return mysql.connector.connect(**DB_CONFIG)

    def setup_database(self):
        try:
            conn = mysql.connector.connect(
                host=DB_CONFIG['host'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password']
            )
            cursor = conn.cursor()

            # Create database and table
            cursor.execute("CREATE DATABASE IF NOT EXISTS coffee_shop")
            cursor.execute("USE coffee_shop")
            cursor.execute("""
                           CREATE TABLE IF NOT EXISTS sales
                           (
                               id
                               INT
                               AUTO_INCREMENT
                               PRIMARY
                               KEY,
                               date
                               VARCHAR
                           (
                               20
                           ),
                               payment_type VARCHAR
                           (
                               10
                           ),
                               amount DECIMAL
                           (
                               10,
                               2
                           ),
                               coffee_type VARCHAR
                           (
                               50
                           )
                               )
                           """)

            # Insert data
            cursor.execute("DELETE FROM sales")
            cursor.executemany(
                "INSERT INTO sales (date, payment_type, amount, coffee_type) VALUES (%s, %s, %s, %s)",
                SAMPLE_DATA
            )

            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            st.error(f"Setup failed: {e}")
            return False

    def run_query(self, query):
        try:
            conn = self.get_connection()
            df = pd.read_sql(query, conn)
            conn.close()
            return df
        except Exception as e:
            st.error(f"Query failed: {e}")
            return pd.DataFrame()

    def show_metrics(self):
        col1, col2, col3 = st.columns(3)

        # Get metrics
        total_sales = self.run_query("SELECT SUM(amount) as total FROM sales")
        total_orders = self.run_query("SELECT COUNT(*) as count FROM sales")

        total = total_sales['total'].iloc[0] if not total_sales.empty else 0
        orders = total_orders['count'].iloc[0] if not total_orders.empty else 0
        avg = total / orders if orders > 0 else 0

        col1.metric("Total Sales", f"${total:.2f}")
        col2.metric("Orders", orders)
        col3.metric("Avg Order", f"${avg:.2f}")

    def show_charts(self):
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Coffee Sales")
            coffee_data = self.run_query("""SELECT coffee_type, SUM(amount) as total
                                         FROM sales
                                         GROUP BY coffee_type
                                         ORDER BY total DESC""")
            if not coffee_data.empty:
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.bar(coffee_data['coffee_type'], coffee_data['total'], color='brown')
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig)

        with col2:
            st.subheader("Payment Methods")
            payment_data = self.run_query("""
                                          SELECT payment_type, COUNT(*) as count
                                          FROM sales
                                          GROUP BY payment_type
                                          """)

            if not payment_data.empty:
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.pie(payment_data['count'], labels=payment_data['payment_type'], autopct='%1.1f%%')
                st.pyplot(fig)
    def show_data_table(self):
        st.subheader("Recent Sales")
        recent_data = self.run_query("SELECT * FROM sales ORDER BY id DESC LIMIT 10")
        if not recent_data.empty:
            st.dataframe(recent_data, use_container_width=True)
    def custom_query_section(self):
        st.subheader("Custom Query")
        query = st.text_area("SQL Query:", "SELECT * FROM sales LIMIT 5")
        if st.button("Execute"):
            result = self.run_query(query)
            if not result.empty:
                st.dataframe(result, use_container_width=True)
    def run(self):
        # Setup button
        if st.button("🔧 Setup Database"):
            if self.setup_database():
                st.success("✅ Database ready!")
            st.rerun()
        st.markdown("---")
        self.show_metrics()
        st.markdown("---")
        self.show_charts()
        st.markdown("---")
        self.show_data_table()
        st.markdown("---")
        self.custom_query_section()

if __name__ == "__main__":
    dashboard = CoffeeDashboard()
    dashboard.run()