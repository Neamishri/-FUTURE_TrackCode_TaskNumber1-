# 📊 Business Sales Dashboard in Python (Streamlit)

import pandas as pd
import streamlit as st
import plotly.express as px

# ----------------------------
# 1. Load Data (replace with your dataset)
# ----------------------------
@st.cache_data
def load_data():
    # Example dataset (you can replace with "ecommerce_sales.csv")
    data = pd.DataFrame({
        "OrderID": [1,2,3,4,5,6,7,8,9,10],
        "Product": ["Shoes","Shirt","Shoes","Laptop","Phone","Shirt","Shoes","Laptop","Phone","Shoes"],
        "Category": ["Fashion","Fashion","Fashion","Electronics","Electronics","Fashion","Fashion","Electronics","Electronics","Fashion"],
        "Quantity": [2,1,3,1,2,4,1,2,3,2],
        "Price": [50,20,50,800,500,20,50,800,500,50],
        "OrderDate": pd.date_range(start="2024-01-01", periods=10, freq="M")
    })
    data["Sales"] = data["Quantity"] * data["Price"]
    return data

df = load_data()

# ----------------------------
# 2. Dashboard Title
# ----------------------------
st.title("📊 E-Commerce Business Sales Dashboard")

# ----------------------------
# 3. KPIs
# ----------------------------
total_sales = df["Sales"].sum()
total_orders = df["OrderID"].nunique()
avg_order_value = total_sales / total_orders

st.metric("Total Sales ($)", f"{total_sales:,.0f}")
st.metric("Total Orders", total_orders)
st.metric("Avg Order Value ($)", f"{avg_order_value:,.0f}")

# ----------------------------
# 4. Best-Selling Products
# ----------------------------
st.subheader("🏆 Best-Selling Products")
top_products = df.groupby("Product")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False)
fig1 = px.bar(top_products, x="Product", y="Sales", color="Product", title="Top Products by Sales")
st.plotly_chart(fig1)

# ----------------------------
# 5. Sales Trends
# ----------------------------
st.subheader("📈 Monthly Sales Trend")
monthly_sales = df.groupby(df["OrderDate"].dt.to_period("M"))["Sales"].sum().reset_index()
monthly_sales["OrderDate"] = monthly_sales["OrderDate"].astype(str)
fig2 = px.line(monthly_sales, x="OrderDate", y="Sales", markers=True, title="Sales Trend Over Time")
st.plotly_chart(fig2)

# ----------------------------
# 6. Revenue by Category
# ----------------------------
st.subheader("📂 Revenue by Category")
cat_sales = df.groupby("Category")["Sales"].sum().reset_index()
fig3 = px.pie(cat_sales, names="Category", values="Sales", title="Revenue Distribution by Category")
st.plotly_chart(fig3)

# ----------------------------
# 7. Filter Options
# ----------------------------
st.sidebar.header("🔎 Filters")
selected_category = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())
filtered_df = df[df["Category"].isin(selected_category)]

st.subheader("📊 Filtered Sales Data")
st.dataframe(filtered_df)
