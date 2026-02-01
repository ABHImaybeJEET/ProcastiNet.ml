import pandas as pd

df = pd.read_csv("synthetic_tasks.csv")
print(df.groupby("user_style")["start_time"].mean())
