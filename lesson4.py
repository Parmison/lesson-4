import pandas as pd

DF = pd.read_csv("/Users/parmisazizi/Downloads/Coding Documents/Data sience/__pycache__/titanic.csv")

print(DF.head())
print(DF.info())

#select multiple collums together

name_age = DF[["Name","Age"]]

print(name_age.head())

#filtering out the rows

about_35 = DF[DF["Age"]>35]

print(about_35.head())

about_50 = DF[DF["Age"]>50]

print(about_50.head())