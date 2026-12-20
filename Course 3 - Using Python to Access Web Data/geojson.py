import urllib.parse
import urllib.request
import json

api_key = 42
serviceurl = 'http://py4e-data.dr-chuck.net/json?'

address = input('Enter location: ')

# encode the parameters to get url
parms = dict()
parms['address'] = address
parms['key'] = api_key
url = serviceurl + urllib.parse.urlencode(parms)

print("Retrieving: " + url)
uh = urllib.request.urlopen(url)
data = uh.read().decode()
print('Retrieved', len(data), 'characters')

js = json.loads(data)
print("Retrieved: ", json.dumps(js, indent=1))

print("Place id: ", js['results'][0]['place_id'])
print("Lat: ", js['results'][0]['geometry']['location']['lat'])
print("Lng: ", js['results'][0]['geometry']['location']['lng'])
print("Locality: ", js['results'][0]['address_components'][0]['long_name'])
print("City/Town: ", js['results'][0]['address_components'][1]['long_name'])
print("State: ", js['results'][0]['address_components'][2]['long_name'])
print("Country: ", js['results'][0]['address_components'][3]['long_name'])
print("Type: ", js['results'][0]['types'])
print("Address: ", js['results'][0]['formatted_address'])
