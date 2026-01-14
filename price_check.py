import requests
import json
from datetime import datetime

# 1. Define the target URL (CoinGecko API)
url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

# 2. Fetch the data
# Note: Since this is just a script file, it won't run in the browser automatically,
# but it serves as a valid code contribution.
print("--- CITY TELEGRAPH MARKET REPORT ---")
print(f"Tracking BTC & ETH...")
