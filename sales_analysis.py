import pandas as pd
import matplotlib.pyplot as plt

# Đọc dữ liệu
data = pd.read_csv("Data/sales_data_sample.csv", encoding='cp1252')

# Xóa dữ liệu rỗng
data = data.dropna()

# Chuyển kiểu dữ liệu
data['QUANTITYORDERED'] = data['QUANTITYORDERED'].astype(int)
data['PRICEEACH'] = data['PRICEEACH'].astype(float)

# Tạo cột doanh thu
data['Sales'] = data['QUANTITYORDERED'] * data['PRICEEACH']

# Tạo cột tháng
data['ORDERDATE'] = pd.to_datetime(data['ORDERDATE'])
data['Month'] = data['ORDERDATE'].dt.month

# Doanh thu theo tháng
monthly_sales = data.groupby('Month')['Sales'].sum()

plt.bar(monthly_sales.index, monthly_sales.values)
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Revenue by Month")
plt.show()

# Thành phố doanh thu cao
data['City'] = data['CITY']

city_sales = data.groupby('City')['Sales'].sum()

plt.bar(city_sales.index, city_sales.values)
plt.xticks(rotation=90)
plt.title("Revenue by City")
plt.show()

# Sản phẩm bán chạy
product_sales = data.groupby('PRODUCTCODE')['QUANTITYORDERED'].sum()

plt.bar(product_sales.index, product_sales.values)
plt.xticks(rotation=90)
plt.title("Top Selling Products")
plt.show()