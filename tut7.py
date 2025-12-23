#Pandas DataFrame head() attribute

import pandas as pd

data = {
    'Student': ["amit", " John","Jacob", "David","Nathan","Steve"],
    'Rank': [1,4,3,5,6,2],
    'Marks':[95,70,80,60,55,90]
}

#create a Dataset
df = pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE','RowF'])

print("Student Recorde \n\n",df)

print("first 5 rows : \n",df.head())
#it prints first five rows ascending order mai nhi krega ye bas jo pehle 5 rows h use print ker dega

print("first 3 rows : \n",df.head(3))
#first 3 rows