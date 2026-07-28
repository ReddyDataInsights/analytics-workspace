import numpy as np
import pandas as pd

df = pd.DataFrame(
    {"A": [1, 2, np.nan, 4], "B": [5, np.nan, np.nan, 8], "C": [9, 10, 11, 12]}
)

print(df)
