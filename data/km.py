import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd

url = "https://ind.nl/nl/openbaar-register-erkende-referenten/openbaar-register-arbeid-regulier-kennismigranten"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

data = []
container = soup.find('div', class_='paragraph--wysiwyg')
table_html = str(container.find('table'))
df = pd.read_html(table_html)[0]

output_path = 'km_sponsors.csv'

df.to_csv(output_path, index=False, encoding='utf-8')

print(f"DataFrame saved to {output_path}")
