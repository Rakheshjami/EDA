import pandas as pd
data={
    "Name":["Ravi","Priya","Arun","Sneha","Kiran","Anjali","Vikram","Meena"],
    "Age":[22,24,21,25,23,26,20,27],
    "City":["Hyderabad","Chennai","Bangalore","Hyderabad","Mumbai","Chennai","Bangalore","Mumbai"],
    "Salary":[30000,40000,28000,50000,35000,45000,25000,55000]
}
df=pd.DataFrame(data)
print(df)
print("-----------------------------")
print(df['Name'])
print("-----------------------------")
print(df.loc[0:,['Name','Salary']])
print("-----------------------------")
print(df[df['Age']>23])
print("-----------------------------")
print(df[df['Salary']>4000])
print("-----------------------------")
print(df[df['City']=='Chennai'])
print("-----------------------------")
print(df[(df['Salary']>35000) & (df['Age']>22)])
print("-----------------------------")
print(df[(df['City']=='Mumbai')|(df['City']=='Bangalore')])
print("-----------------------------")
print(df[df['Salary']>30000][['Name','Salary']])
print("-----------------------------")
print(df[1:4])
print("-----------------------------")
print(df.loc[1:3,['Name','Age']])
print("-----------------------------")
print(df.loc[[0,3,6]])
print("-----------------------------")
print(df.loc[2:5])
print("-----------------------------")
df.rename(columns={'Name':'Employee_name','Age':'Employee_age','City':'Location','Salary':'Monthly_salary'},inplace=True)
print(df)
print("-----------------------------")
print(df[(df['Employee_age']>=22)&(df['Employee_age']<=26)][['Employee_name','Monthly_salary','Location']])


