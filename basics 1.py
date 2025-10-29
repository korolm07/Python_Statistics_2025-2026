import pandas as pd
import numpy as np
print(pd.__version__)
url = 'https://raw.githubusercontent.com/mattharrison/datasets/master/data/ames-housing-dataset.zip'
df = pd.read_csv (url, engine = 'pyarrow', dtype_backend = 'pyarrow') # PyArrow is faster and takes less memory
#df = pd.read_csv(url)
print(df.head)
print(df.shape) #gives rows and columns amount
print(df.describe()) # num here means number of non missing values
print(df.dtypes)
print(df.select_dtypes('string').describe().T)
print((df
 .select_dtypes('string')
 .eq('')
 .mean() 
 .mul(100)
 .pipe(lambda ser: ser[ser > 0])
))
print(df
 .query('`Pool QC`.isna()'))

print(df
 .query('`Pool QC` == "NA"')
)
# Fill in empty string with 'Not Applicable'
(df
 .assign(
     **df.select_dtypes('string').replace('', 'Not Applicable'))
)
# Examining unique values
# Note the empty string
print(df
 .Electrical
 .value_counts()
)
print((df
 .query('Electrical == ""')
))