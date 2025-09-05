import requests
from datetime import datetime
import matplotlib.pyplot as plt

API_KEY = "4RXVXWBXPPUM9GABZ375FIG89PBZRA881B"
ADDRESS = "0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97"
ETH_DECIMALS = 10**18

# Fetch transactions
URL = f"https://api.etherscan.io/api?module=account&action=txlist&address={ADDRESS}&startblock=0&endblock=99999999&page=1&offset=10000&sort=asc&apikey={API_KEY}"
response = requests.get(URL)
data = response.json()

if data.get("status") != "1":
    print("Error fetching transactions:", data.get("message"))
    exit()

transactions = data.get("result", [])
print(f"Total transactions: {len(transactions)}")

# Sort by timestamp
transactions = sorted(transactions, key=lambda x: int(x['timeStamp']))

# Balance tracking
address_lower = ADDRESS.lower()
timestamps, balances = [], []
current_balance = 0

for tx in transactions:
    if tx['isError'] == '1':
        continue  # skip failed txs

    value = int(tx['value']) / ETH_DECIMALS
    timestamp = datetime.utcfromtimestamp(int(tx['timeStamp']))

    if tx['to'].lower() == address_lower:
        current_balance += value
    elif tx['from'].lower() == address_lower:
        current_balance -= value

    timestamps.append(timestamp)
    balances.append(current_balance)

# Plot
plt.figure(figsize=(12, 6))
plt.plot(timestamps, balances, marker='o', linestyle='-', color='purple', linewidth=2)
plt.title('ETH Balance Over Time')
plt.xlabel('Date')
plt.ylabel('Balance (ETH)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
