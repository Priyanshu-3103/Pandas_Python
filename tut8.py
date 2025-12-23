#Pandas datFrame Tail() method

import pandas as pd

data = {
    'Student': ["amit", " John","Jacob", "David","Nathan","Steve"],
    'Rank': [1,4,3,5,6,2],
    'Marks':[95,70,80,60,55,90]
}

#create a Dataset
df = pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE','RowF'])

print("Student Recorde \n\n",df)

print("last 5 rows : \n",df.tail())

