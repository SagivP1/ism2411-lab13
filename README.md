#Reflection Questions

#1. A boolean filter checks every row against a condition, like "is the region South?", and keeps only the rows where the answer is True.

2. df["revenue"] gives you a Series, which is just one column of values, and df[["revenue"]] gives you a DataFrame with one column. It matters when a function needs a table instead of a list, or when you want to pick more than one column.

3. Pandas saves every step as code, so next month I can rerun the same script on new data in seconds instead of redoing all the filters and formulas by hand in Excel.
