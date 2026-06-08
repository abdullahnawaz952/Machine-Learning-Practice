import numpy as np
import pandas as pd
df=pd.read_csv("loan.csv")
df.head(3)
#df.isnull().sum()
#df.columns
df.columns
from sklearn.impute import SimpleImputer
s=SimpleImputer(strategy="most_frequent")
d=['Account_Number', 'Customer_Name', 'Loan_Type', 'Total_Loan_Amount',
       'Amount_Paid', 'Remaining_Balance', 'Monthly_Installment',
       'Loan_Status', 'City', 'Contact_Number']
d=pd.DataFrame(s.fit_transform(df[d]))
d.head(4)
d.columns
from sklearn.impute import SimpleImputer
s=SimpleImputer(strategy="most_frequent")
d=['Account_Number', 'Customer_Name', 'Loan_Type', 'Total_Loan_Amount',
       'Amount_Paid', 'Remaining_Balance', 'Monthly_Installment',
       'Loan_Status', 'City', 'Contact_Number']
d=pd.DataFrame(s.fit_transform(df[d],column=df.columns))
from sklearn.impute import SimpleImputer
s=SimpleImputer(strategy="most_frequent")
d=['Account_Number', 'Customer_Name', 'Loan_Type', 'Total_Loan_Amount',
       'Amount_Paid', 'Remaining_Balance', 'Monthly_Installment',
       'Loan_Status', 'City', 'Contact_Number']
d=pd.DataFrame(s.fit_transform(df[d],columns=df.columns))
from sklearn.impute import SimpleImputer
s=SimpleImputer(strategy="most_frequent")
d=['Account_Number', 'Customer_Name', 'Loan_Type', 'Total_Loan_Amount',
       'Amount_Paid', 'Remaining_Balance', 'Monthly_Installment',
       'Loan_Status', 'City', 'Contact_Number']
d=pd.DataFrame(s.fit_transform(df[d],columns=d))
from sklearn.impute import SimpleImputer
s=SimpleImputer(strategy="most_frequent")
c=['Account_Number', 'Customer_Name', 'Loan_Type', 'Total_Loan_Amount',
       'Amount_Paid', 'Remaining_Balance', 'Monthly_Installment',
       'Loan_Status', 'City', 'Contact_Number']
arr=pd.DataFrame(s.fit_transform(df[c]))
d.head(4)
d.columns
df[c]=arr
df
%history -f my_code.py
