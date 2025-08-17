import pandas as pd
import numpy as np
exam_data = {
    'name':['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Micheal', 'Matthew','Laura', 'Kevin', 'Jonas'],
    'score':['12.5', '10.13', '20', '13.12', '14.6', '20', '0', '7.5', '19.8', '20'],
    'attempts':['1, 2, 1, 4, 6, 1, 5, 3, 1, 4, 1'],
    'qualify':['yes', 'yes', 'yes', 'no', 'no', 'yes', 'no', 'no', 'yes', 'yes'],
    
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
df = pd.DataFrame(exam_data, index=labels)
print("Summary of the basic information about this DataFrame and its data: ")
print(df.info())
print("\nDataFrame: ")
print(df)