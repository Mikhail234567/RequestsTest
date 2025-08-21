import requests
import pytest

URL =  'https://api.pokemonbattle.ru/v2'
TOKEN = 'd37763d77af2310d663b0b8541fd61c1'
HEADER = {'Content-Type' : 'application/json', 'trainer_token':TOKEN}
TRAINER_ID = '38096'

def status_code():
    response = requests.get(url = f'{URL}/trainers', headers = HEADER)
    assert response.status_code == 200

def test_part_of_response():
    response = requests.get(url = f'{URL}/trainers/38096', params = {'trainer_id' : TRAINER_ID})
    assert response.json()['trainer_name'] == 'Барон Арамас'