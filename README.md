
# MongoDB E-Commerce Analytics Project

## Overview
This project is a MongoDB-based E-Commerce Analytics pipeline built using Python. It demonstrates data generation, storage, aggregation, and visualization of an e-commerce platform, including:

- Customers, products, and orders
- Aggregation queries for insights
- Data visualization for revenue, top products, and top customers

This project is designed to be portfolio-ready and demonstrates skills relevant for Data Engineering, Data Analytics, and Data Science roles.

---

## Tech Stack
- MongoDB Atlas (Cloud Database)
- **Python 3.12+**
- Libraries:
  - `pymongo` → for MongoDB connection and operations
  - `pandas` → for data analysis
  - `matplotlib` → for visualizations
  - `faker` → for generating synthetic customer and order data
  - `certifi` → for SSL certificate verification

---

## Folder Structure

mongo_ecommerce_analysis/
├─ config/ → MongoDB connection configuration
├─ db_setup/ → Scripts to create collections and indexes
├─ data_generation/ → Scripts to generate customers, products, and orders
├─ queries/ → Scripts for analytics queries (Revenue, Top Products, LTV)
├─ analytics/ → Dashboard and visualization scripts
├─ requirements.txt → Python dependencies
└─ README.md → This file


---

## Setup Instructions

1. **Clone the project** or download the folder.  

2. **Install dependencies**:

```bash
pip install -r requirements.txt
Set up MongoDB Atlas cluster:

Create a Free Tier cluster at MongoDB Atlas

Create a database user (e.g., db_user) with a password

Whitelist your IP address (or 0.0.0.0/0 for testing)

Copy the connection string (mongodb+srv://<user>:<password>@cluster0.mongodb.net/<db_name>?retryWrites=true&w=majority)

Update config/db_config.py with your connection string:

from pymongo import MongoClient
import certifi

MONGO_URI = "your_connection_string_here"
client = MongoClient(MONGO_URI, tls=True, tlsCAFile=certifi.where())
db = client.get_database()
Running the Project
Step 1: Create Collections
python -m db_setup.create_collections
Step 2: Generate Data
python -m data_generation.generate_customers
python -m data_generation.generate_products
python -m data_generation.generate_orders
Step 3: Create Indexes
python -m db_setup.create_indexes
Step 4: Run Analytics Queries
python -m queries.revenue_analysis
python -m queries.top_products
python -m queries.customer_ltv
Step 5: Generate Dashboard
python -m analytics.sales_dashboard
All scripts are ready to run in Colab or local Python environment. Ensure your MongoDB Atlas cluster allows your IP.

Key Insights Generated
Monthly Revenue: Bar chart for each month

Top Products: Top-selling products by quantity

Top Customers: Lifetime Value (LTV) of customers

Data Generation: 1000 customers, 200 products, 5000 orders

Future Enhancements
Build interactive dashboards using Streamlit or Plotly

Customer segmentation and RFM analysis

Product category performance and predictive sales

Integration with real e-commerce APIs

Author
Yash Chabukswar
Data Science & Analytics Enthusiast
