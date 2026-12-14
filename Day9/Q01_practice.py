# Select your dataset and load it (CSV via pandas, or a manually created dataset with NumPy/lists).


import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('Student_marks_data.csv')
print(df.describe())
print('--------------------')
print(df.head())

