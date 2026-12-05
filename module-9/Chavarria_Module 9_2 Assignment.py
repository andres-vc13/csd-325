#Module 9.2 Assignment
#"APIs"
#Andres Chavarria
#12/04/26

#import 'requests' and 'json' libraries
import requests
import json

#test connection/ provide bounding box in order to get passed error
url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": 27.5064,
	"longitude": -99.5075,
	"hourly": "temperature_2m",
	"timezone": "America/Chicago",
}

response = requests.get(url, params)
print("Open-Meteo status code:", response.status_code)
print()

#print unformatted response
print(response.json())
print()

#create formatted print
def jprint(lar_temp):
	text = json.dumps(lar_temp, sort_keys=True, indent=4)
	print(text)

jprint(response.json())