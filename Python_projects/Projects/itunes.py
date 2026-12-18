import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term= " + sys.argv[1])

#http://www.omdbapi.com/?s=batman&apikey=thewdb  <--- it returns movie name, release year, poster

retrieved = response.json()
for need in retrieved["results"]:
    print(need["trackName"])
