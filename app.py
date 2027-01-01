import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("data/Online Shopping Dataset.csv")
df["Total_Sales"] =df["Online_Spend"]+df["Offline_Spend"]


gender = ['Male' , 'Female']
location = [ 'Chicago' , 'California' , 'New York' , 'New Jersey' , 'Washington DC']
product_category = ['Apparel' , 'Nest-USA' , 'Office' , 'Drinkware' , 'Lifestyle' , 'Nest' , 'Bags' , 'Headgear' , 'Notebooks & Journals' , 'Waze' , 'Nest-Canada' , 'Bottles' , 'Accessories' , 'Fun' , 'Gift Cards' , 'Housewares' , 'Google' , 'More bags' , 'Android']
month = [1,2,3,4,5,6,7,8,9,10,11,12]


#Filter
st.title("Filter")

gender = st.selectbox("Gender" , gender)
if gender == "Male":
    gender = "M"
else :
    gender = "F"

location = st.selectbox("Location" , location)
product_category = st.selectbox("Product Category" , product_category)
month = st.selectbox("Month" , month)

if st.button("Apply"):


    #Business Overview
    filter_df = df[(df["Gender"] == gender) & (df["Location"] == location) & (df["Product_Category"] == product_category) & (df["Month"] == month)]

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

    fig = px.bar(sales_comparison.index , sales_comparison.values)
    st.plotly_chart(fig, use_container_width=True)

