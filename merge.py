import pandas as pd

# 1. Teeno files ko read karein
apple = pd.read_csv('apple.csv')
netflix = pd.read_csv('netflix.csv')
tesla = pd.read_csv('tesla.csv')

# 2. Source column add karein (Ye step project ke liye zaroori hai)
apple['Source'] = 'Apple'
netflix['Source'] = 'Netflix'
tesla['Source'] = 'Tesla'

# 3. Teeno ko merge karein
all_stocks = pd.concat([apple, netflix, tesla], ignore_index=True)

# 4. Date column ko sahi format mein convert karein
all_stocks['Date'] = pd.to_datetime(all_stocks['Date'])

# 5. Final file save karein
all_stocks.to_csv('master_stocks.csv', index=False)

print("Data successfully merge ho gaya hai aur 'master_stocks.csv' ban gayi hai!")
print(all_stocks.head()) # Check karne ke liye ke column add hua ya nahi