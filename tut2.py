# Pandas Dataframe Ndim Attribute

import pandas as pd

data = {
    'Student': ["amit", " John","Jacob", "David","Steve"],
    'Rank': [1,4,3,5,2],
    'Marks':[95,70,80,60,90]
}

#create a Dataset
df = pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE'])

print("Student Recorde \n\n",df)

print("Number of dimension \n", df.ndim)

#rows * column hai isliye 2D dimenion hai agar rows*column*depth hota to 3D dimension hota .
