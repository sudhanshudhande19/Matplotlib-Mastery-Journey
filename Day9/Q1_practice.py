import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('Student_marks_data.csv')
print(df.info())
print('--------------------')
print(df.describe())
print('--------------------')
print(df.head())
print('---------------------')
print(df.tail())
