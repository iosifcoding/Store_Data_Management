Store Sales Data & Management System

Project Overview

This project is a comprehensive system designed for managing simple e-commerce data (Customers, Products, Orders) using an **SQLite** database and performing **Data Analysis** and **Visualization** using Python. The goal is to extract key business insights such as total revenue, customer spending habits, and product popularity.\

Technology Stack

| Component | Technology | Role |\
| :--- | :--- | :--- |\
| **Database** | **SQLite** | [cite_start]Local, file-based relational database for data storage (`store.db`). [cite: 1] |\
| **Query Language** | **SQL** | [cite_start]Used for creating tables (`tables.sql`), inserting data (`data.sql`), and running complex analytical queries (`queries.sql`). [cite: 2, 4, 6] |\
| **Analytics & Viz** | **Python** | Used with Pandas for data handling and Matplotlib for generating data visualizations (`generate_charts.py`). |\

Data Structure (Schema)

The database schema is defined in `tables.sql` and includes the following three tables with appropriate Primary and Foreign Key constraints:\

* **Customers**: `id`, `full_name`, `email`, `city`\
* **Products**: `id`, `name`, `category`, `price`\
* **Orders**: `id`, `customer_id`, `product_id`, `quantity`, `order_date`\

Key Analytical Queries (SQL Examples)

The `queries.sql` file contains multiple complex SQL queries used to drive the analysis:\

* **Total Revenue** (Query #9): Calculates the sum of all sales (`SUM(Products.price * Orders.quantity)`).\
* **Customer Spending** (Query #6): Groups orders by customer to determine the total amount spent by each individual.\
* **Most Popular Product** (Query #10): Identifies the product with the highest number of orders/quantity ordered.\

Data Visualizations

The `generate_charts.py` script executes the analytical SQL queries and transforms the results into visual insights:\

### 1. Customer Spending (Bar Chart)\

A bar chart illustrating the total value of orders placed by each customer. (Based on Query #6).\

![Bar chart showing total spending per customer](customer_spending.png)\

### 2. Product Popularity (Pie Chart)\

A pie chart showing the distribution of orders per product, providing a quick view of the most popular items. (Based on Query #10).\

![Pie chart showing product order distribution](product_popularity_pie.png)\

How to Run Visualizations\

To reproduce the charts, you need Python and the necessary libraries:\

1.  **Requirements:** Ensure you have Python, `sqlite3` (usually built-in), `pandas`, and `matplotlib` installed.\
    ```bash\
    pip install pandas matplotlib\
    ```\
2.  **Execution:** Run the Python script:\
    ```bash\
    python generate_charts.py\
    ```\
    This will connect to `store.db`, run the queries, and generate/update the `.png` image files.}