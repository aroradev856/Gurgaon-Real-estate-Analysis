import pandas as pd
import matplotlib.pyplot as plt
from pandas import read_csv
import seaborn as sns

df=read_csv('data.csv')


# Data cleaning

df.columns=df.columns.str.lower().str.strip().str.replace(' ','_')
print(df.columns.tolist())
df.drop_duplicates()

# Numerical Columns Cleaning

df['price']=df['price'].astype(str).str.replace(',','').astype(float)
df['area']=df['area'].astype(str).str.replace(',','').astype(float)
df['rate_per_sqft']=df['rate_per_sqft'].astype(str).str.replace(',','').astype(float)   

# Categorical Columns Cleaning

df['status']=df['status'].str.strip().str.lower()
df['rera_approval']=df['rera_approval'].str.strip().str.lower().map({'approved by rera':'true','not approved by rera':'false'})
df['flat_type']=df['flat_type'].str.strip().str.lower()


df.drop_duplicates()
# print(df)
# print(df.info())

# 1. Which is the costliest flat in the dataset?

costliest_flat=df.loc[df['price'].idxmax()]
print(f"The costliest flat in the dataset is a {costliest_flat['bhk_count']} BHK {costliest_flat['flat_type']} located in {costliest_flat['locality']}, built by {costliest_flat['builder_name']}. It is currently {costliest_flat['status']} and has a price of {costliest_flat['price']} with a rate per sqft of {costliest_flat['rate_per_sqft']}. The flat is part of the society named {costliest_flat['society']} and the company name is {costliest_flat['company_name']}. RERA approval status: {'Approved' if costliest_flat['rera_approval'] else 'Not Approved'}.")

# 2. Which locality has the highest average price ?

locality_avg_price=df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {locality_avg_price}.")
print(df.groupby('locality')['price'].mean().sort_values(ascending=False).head(20))

# 3. Which locality has the highest rate per sqft?
locality_avg_rate_per_sqft=df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest average rate per sqft is {locality_avg_rate_per_sqft}.")
print(df.groupby('locality')['rate_per_sqft'].mean().sort_values(ascending=False).head(20))

# 4. Do ready to move properties cost more than under construction properties? 
ready_to_move_avg_price=df[df['status']=='ready to move']['price'].mean()
under_construction_avg_price=df[df['status']=='under construction']['price'].mean()
print(f"Average price of ready to move properties: {ready_to_move_avg_price}")
print(f"Average price of under construction properties: {under_construction_avg_price}")

if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move properties cost more than under construction properties.")
else:
    print("Under construction properties cost more than ready to move properties.")

# 5. Do rera approved properties command a price premium ? 

rera_approved_avg_price=df[df['rera_approval']==True]['price'].mean()
rera_not_approved_avg_price=df[df['rera_approval']==False]['price'].mean()
print(f"Average price of RERA approved properties: {rera_approved_avg_price}")
print(f"Average price of RERA not approved properties: {rera_not_approved_avg_price}")

if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA approved properties command a premium.")
else:
    print("RERA not approved properties command a premium.")

# 6. How does area impact price ?

# sns.scatterplot(x='area',y='price',data=df)
# plt.title('Area vs Price')
# plt.xlabel('Area (sqft)')
# plt.ylabel('Price')
# plt.show()

# 7. Which BHK configuration is most expensive based on per sqft?

bhk_avg_rate_per_sqft=df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax()
print(f"The BHK configuration with the highest average rate per sqft is {bhk_avg_rate_per_sqft} BHK.")

# 8. Which property type is the coolest based on per sqft ?

flat_type_avg_rate_per_sqft=df.groupby('flat_type')['rate_per_sqft'].mean().idxmax()
print(f"The property type with the highest average rate per sqft is {flat_type_avg_rate_per_sqft}.")

# 9. Do certain builders price higher based on per sqft ?

builder_avg_rate_per_sqft=df.groupby('builder_name')['rate_per_sqft'].mean().idxmax()
print(f"The builder with the highest average rate per sqft is {builder_avg_rate_per_sqft}.")

# 10. Are larger homes more expensive than per sq ft ?

sns.scatterplot(x='area',y='rate_per_sqft',data=df)
plt.title('Area vs Rate per sqft')
plt.xlabel('Area (sqft)')
plt.ylabel('Rate per sqft')
plt.show()