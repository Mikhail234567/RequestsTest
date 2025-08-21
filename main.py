import requests

URL =  'https://api.pokemonbattle.ru/v2'
TOKEN = 'd37763d77af2310d663b0b8541fd61c1'
HEADER = {'Content-Type' : 'application/json', 'trainer_token':TOKEN}
body_new = {
    "name": "Бульбазавр",
    "photo_id": 12
}
body_name = {
    "pokemon_id": "378788",
    "name": "Lake",
    "photo_id": 2
}
body_pokeball = {
    "pokemon_id": "378788"
}

'''response = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = body_new)
print(response.text)'''

'''response_new = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = body_name)
print(response_new.text)'''

'''response_pokeball = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_pokeball)
print(response_pokeball.text)'''

