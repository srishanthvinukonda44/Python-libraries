#Empty Data
'''import pandas as pd

df = pd.read_csv('data.csv')

df.dropna(inplace = True)

print(df.to_string())'''


#Replace data
'''import pandas as pd

df = pd.read_csv('data.csv')

df.fillna({"Calories": 130}, inplace=True)

print(df.to_string())'''


#mean(), median(), mode()
'''import pandas as pd

df = pd.read_csv('data.csv')

x = df["Calories"].mode()[0]

df.fillna({"Calories": x}, inplace=True)

print(df.to_string())'''


#wrong format
'''import pandas as pd

df = pd.read_csv('data.csv')

df['Date'] = pd.to_datetime(df['Date'], format='mixed')

print(df.to_string())'''


#Wrong data
import pandas as pd

# Example DataFrame
data = {
    "Duration": [100, 150, 90, 200, 130],
    "Task": ["A", "B", "C", "D", "E"]
}
df = pd.DataFrame(data)

print("Before:\n", df)

# Cap all Duration values at 120
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120

print("\nAfter:\n", df)
