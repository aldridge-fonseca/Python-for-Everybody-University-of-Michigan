# Run with Python 3.11+ and -P to use the installed Beautiful Soup package.
import urllib.request
from bs4 import BeautifulSoup
import re

url = input('Enter URL - ')
count = int(input('Enter Count - '))
position = int(input('Enter Position - '))
for step in range(count + 1):
    print("Retrieving:  " + url)
    html = urllib.request.urlopen(url).read()
    if step < count:
        soup = BeautifulSoup(html, 'html.parser')
        url = soup('a')[position - 1]['href']

name = re.findall(r'by_(.+)\.html$', url)
print(name[0])
