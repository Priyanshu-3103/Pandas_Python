#Pandas DataFrame index attribute

import pandas as pd

data = {
    'Student': ["amit", " John","Jacob", "David","Steve"],
    'Rank': [1,4,3,5,2],
    'Marks':[95,70,80,60,90]
}

#create a Dataset
df = pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE'])

print("Student Recorde \n\n",df)

print("\n Indexes : \n",df.index)