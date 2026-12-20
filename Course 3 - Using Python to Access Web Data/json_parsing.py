import urllib.request
import json

url = input('Enter - ')
print("Retrieving: " + url)
js = json.loads(urllib.request.urlopen(url).read())
print("Retrieved: ", json.dumps(js, indent=2))

sum = 0
for comment in js['comments']:
    sum += int(comment['count'])

print(sum)
