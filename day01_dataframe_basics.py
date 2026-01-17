import pandas as pd

# DataFrame 생성
data = {
    "item": ["apple", "banana", "orange"],
    "price": [1000, 800, 1200],
    "qty": [10, 20, 15]
}

df = pd.DataFrame(data)

print(df)
