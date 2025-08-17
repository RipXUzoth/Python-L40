import pandas as pd
import numpy as np
exam_data = {
    'name':['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Micheal', 'Matthew','Laura', 'Kevin', 'Jonas'],
    'score':[12.5, 10.13, 20, np.nan, 14.6, 20, np.nan, 7.5, 19.8, 20],
    'attempts':['1, 2, 1, 4, 6, 1, 5, 3, 1, 4, 1'],
    'qualify':['yes', 'yes', 'yes', 'no', 'no', 'yes', 'no', 'no', 'yes', 'yes'],
    
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
df = pd.DataFrame(exam_data, index=labels)
# ---------Manipulations----------
print("\nDisplay first three rows: ")
print(df.head(3))
print("\nDisplay 'name' and 'score' columns: ")
print(df[df['name', 'score']])
print("Students who scored more than 15: ")
print(df[df['score']>15])
print("\nStudents who attempted more than 2 times: ")
print(df[df['attempts']>2])
print("\nRows where score is missing (NaN): ")
print(df[df['score'].isnull()])
print("\nFill missing scores with the mean: ")
df['score'].fillna(df['score'].mean(), inplace=True)
print(df)
print("\nAdd new column 'result' (Pass if qualify = yes): ")
df['result'] = ['Pass' if x=='yes' else 'Fail' for x in df['qualify']]
print(df)
print("\nUpdate Emily's score to 11: ")
df.loc['e', 'score'] = 11
print(df.loc['e'])
print("\nSort DataFrame by score descending: ")
print(df.sort_values(by = 'score', ascending=False))
print("\nGroup by 'qualify' and show average score: ")
print(df.groupby('qualify')['score'].mean())