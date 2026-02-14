import requests
from bs4 import BeautifulSoup
import pandas as pd

#  Website URL
url = "https://www.bbc.com/news"

#  Send request to website
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Extract headlines
headlines = soup.find_all("h2")

news_data = []

for headline in headlines:
    text = headline.get_text().strip()
    if text and len(text) > 30:
        news_data.append(text)

#  Create DataFrame
df = pd.DataFrame(news_data, columns=["Headline"])

#  Save to CSV
df.to_csv("bbc_headlines.csv", index=False)

#  Display summary
print("Total headlines collected:", len(df))
print("\nSample headlines:\n")
print(df.head())
