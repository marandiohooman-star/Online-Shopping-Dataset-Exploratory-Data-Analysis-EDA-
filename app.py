import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("data/Online Shopping Dataset.csv")
df["Total_Sales"] =df["Online_Spend"]+df["Offline_Spend"]


gender = ['M' , 'F']
location = [ 'Chicago' , 'California' , 'New York' , 'New Jersey' , 'Washington DC']
product_category = ['Apparel' , 'Nest-USA' , 'Office' , 'Drinkware' , 'Lifestyle' , 'Nest' , 'Bags' , 'Headgear' , 'Notebooks & Journals' , 'Waze' , 'Nest-Canada' , 'Bottles' , 'Accessories' , 'Fun' , 'Gift Cards' , 'Housewares' , 'Google' , 'More bags' , 'Android']
month = [1,2,3,4,5,6,7,8,9,10,11,12]


#Filter
st.title("Filter")

col1, col2= st.columns(2)

with col1:
    gender = st.multiselect("Gender" , gender)
    location = st.multiselect("Location" , location)
with col2:
    product_category = st.multiselect("Product Category" , product_category)
    month = st.multiselect("Month" , month)

if st.button("Apply"):


    #Business Overview
    filter_df = df[(df["Gender"].isin(gender)) & (df["Location"].isin(location)) & (df["Product_Category"].isin(product_category)) & (df["Month"].isin(month))]

    total_sales = filter_df["Total_Sales"].sum()
    customers = filter_df["CustomerID"].nunique()
    quantity = filter_df["Quantity"].sum()
    average_order_value = filter_df["Avg_Price"].mean()


    st.title("Business Overview")


    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", f"${total_sales:,.2f}")
    col2.metric("Customers", f"{customers:,}")
    col3.metric("Quantity", f"{quantity:,}")
    col4.metric("Average Price", f"${average_order_value:,.2f}")

    st.title("Sales Performance")




    sales_comparison = filter_df[["Online_Spend" , "Offline_Spend"]].sum()
    fig = px.bar(sales_comparison , x = ["Online_Spend" , "Offline_Spend"] , y = sales_comparison.values  , title = "Online_Spend Vs Offline_Spend " , color = ['Online' , 'Offline'] , color_discrete_map = {"Online" : "#00C9A7" , "Offline" : "#FF9F43" })
    st.plotly_chart(fig, use_container_width=True)

    sales_by_product_category = filter_df.groupby("Product_Category")["Total_Sales"].sum().reset_index()
    fig = px.bar(sales_by_product_category , x = "Product_Category", y = "Total_Sales" , title = "Sales by Product Category" , )
    st.plotly_chart(fig, use_container_width=True)



    monthly_sales_trend = filter_df.groupby("Month")[["Online_Spend" , "Offline_Spend"]].sum().reset_index()
    fig = px.line(monthly_sales_trend , x = "Month" , y = ["Online_Spend" , "Offline_Spend"] , title = "Monthly Sales Trend" , markers=True ,color_discrete_map={
    "Online_Spend": "#00C9A7" , "Offline_Spend": "#FF9F43"} )
    st.plotly_chart(fig, use_container_width=True)

    salesbygender = filter_df.groupby("Gender")["Total_Sales"].sum().reset_index()
    fig = px.pie(salesbygender , values="Total_Sales", names="Gender" , color = "Gender" , color_discrete_map={"M" : "#5B8FF9" , "F" : "#E78AC3" } , title = "Sales by Gender" , )
    st.plotly_chart(fig, use_container_width=True)
