import warnings
warnings.filterwarnings("ignore")
import pandas as pd
df = pd.read_excel(r"C:\Users\Manoj Goudo\Desktop\Cognifyz\Dataset1.xlsx",engine="openpyxl")
#print(df.head())
#print(df.isnull().sum())
#print(df.Locality)
#print(df.Cuisines)
x = df[["Locality","Cuisines","Votes","Has_Online_delivery","Average_Cost_for_two"]]
y = df.Aggregate_rating
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
L1 = le.fit_transform(df.Locality)
#print(L1[:10])
#print(L1)
x["Locality1"]=L1
x.drop("Locality",axis=1,inplace=True)
C1 = le.fit_transform(df.Cuisines)
x["Cuisines1"]=C1
x.drop("Cuisines",axis=1,inplace=True)
D1 = le.fit_transform(df.Has_Online_delivery)
x["Has_Online_delivery1"]=D1
x.drop("Has_Online_delivery",axis=1,inplace=True)
x["Average_Cost_for_one"]=x.Average_Cost_for_two/2
x.drop("Average_Cost_for_two",axis=1,inplace=True)
from sklearn.model_selection import train_test_split

train_x, test_x, train_y, test_y = train_test_split(x, y, test_size=0.2, random_state=10)
# print(len(train_x),len(train_y),len(test_y))
from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor()
model.fit(train_x, train_y)
#print(model.score(test_x, test_y))
#print(x.head())
from tabulate import tabulate
table1 = list(set(zip(x.Locality1, df.Locality) ))
table1=sorted(table1,key=lambda x: str(x[0]))
#print(tabulate(table1,headers=["Locality ID","Locality Name"],tablefmt="grid"))
table2 = list(set(zip(x.Cuisines1, df.Cuisines) ))
table2=sorted(table2,key=lambda x: str(x[0]))
#print(tabulate(table2,headers=["Cuisines ID","Cuisines Name"],tablefmt="grid"))
Table=zip(table1,table2)
print(tabulate(Table, headers=["Locality","Cuisines"], tablefmt="grid"))
Loc = int(input("Enter the locality ID based on above data:"))
Cui = int(input("Enter the Cuisines ID based on Above data:"))
Vot = int(input("Enter the no.of Votes required:"))
OD = int(input("Enter the Online Delivery Facility(1/0):"))
Cost = int(input("Enter the required cost for one:"))
rate = model.predict([[Loc,Cui,Vot,OD,Cost]])
print("Aggregate_rating : ",rate[0])

