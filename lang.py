from urllib.request import urlopen
import json


lang = input("lang: ")
word = input("word: ")


dict_api = f"https://freedictionaryapi.com/api/v1/entries/{lang}/{word}"

response = urlopen(dict_api).read().decode()


parsed_data = json.loads(response)

senses = parsed_data["entries"][0]["senses"]

for sense in senses[:3]:
    print(sense['definition'])
    print()