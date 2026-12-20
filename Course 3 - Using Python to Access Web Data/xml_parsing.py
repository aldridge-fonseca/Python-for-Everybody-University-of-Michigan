import urllib.request
import xml.etree.ElementTree as ET

url = input('Enter - ')
print("Retrieving: " + url)
xml = urllib.request.urlopen(url).read()
print("Data: \n" + xml.decode())
tree = ET.fromstring(xml)
counts = tree.findall('.//count')

sum = 0
for count in counts:
    sum += int(count.text)

print(sum)
