import numpy as np
import pandas as pd
data = {
    "name":["sahil","sharma","raghu","madhav"],
    "Age":[21,20,24,13],
    "Department":['cse','agri','human department','agriculture'],
    "salary":[23,56,78,98]
}
df =  pd.DataFrame(data)
print(df)
print("=================")
df.head(3)
print(df)
print("========")
print(df.tail(1))
print("+++++++++++++++")
print(df.sample())
print("-=-=-=-=-=-=-=")
print(df.info())
print("---------------------------------------")
print(df.iloc[1:2])
print(df.loc[1:3,["Age","Department"]])
print("0-0-0")
print(df.loc[1:3:2])

## accesse individual columns
print(df["Age"])
## multipe columns nu access krna hoye
print(df[["Age","Department"]])
print(df.drop("Age",axis=1))
print(df.shape)
print(df.dtypes)
df.info

# broadcasting
df["salary"]=df["salary"]+1000
print(df)
## change name

print()
df.rename(columns={"Department":"Dept"},inplace=True)
print(df)
print(df["salary"].unique())
df["promoted salary"]=df["salary"]*10
print(df)
## data cleansing
print("=============")
df.isnull().sum()
print(df)
# to get rid of null values
df.dropna()
print("--=-=-=-==-=-=-=-=-=")
print("dropna",df)
df.dropna(how='any')
print(df)
print("============================")
print(df)
df.dropna(how='all')
print("++++++++++++++++++++++",df)
df.fillna(0)
df["Age"].fillna(df["Age"].mean)
print(df)

df["Age"].fillna(method = "ffill")
print(df)

df["name"] = df["name"].replace("sharma", "charlie")
print(df)

# make duplicates by keeping original at first
df_dup= df[df.duplicated(keep="first")]
df_dup

# make duplicate by keeping original of last

df_dupli= df[df.duplicated(keep="last")]
df_dupli

# apply and lambda
def multiplying_age(x):
    return x * 2  # or whatever logic you want

df["Age"] = df["Age"].apply(multiplying_age)
print(df)
## invalid values
print("_+_+_+_+_+_+_+_+_+_+_+_+_")
df["promoted salary"] = df["promoted salary"].apply(lambda x: x / 10 if x > 650 else x)
print(df)

import pandas as pd
df = pd.DataFrame({
    "name": ["sahil_sharma", "aman_sharma", "mehak_kaur"]
})
df[["first_name", "last_name"]] = df["name"].str.split("_", expand=True)
print(df)
name = "sahil_sharma"
print(name)

### 
print("-----------------------------")
# Apply lambda function to halve each value in "Age" column
df["Age"] = df["Age"].apply(lambda x: x / 2)
# Print updated DataFrame
print(df)

## joins and merge



