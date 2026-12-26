# This function gets all the Pokemon from PokeAPI and stores them into a database.

import requests
import sqlite3

def api2db():
    
    # Gets JSON data from PokeAPI and checks if the request is successful.
    try:
        url = f"https://pokeapi.co/api/v2/pokedex/1/"
        r = requests.get(url)
        pokemon_data = r.json()['pokemon_entries']
        number_of_pokemon = len(pokemon_data)

        string = []

        for i in range(number_of_pokemon):
            name = pokemon_data[i]['pokemon_species']['name']
            url = pokemon_data[i]['pokemon_species']['url']
            string.append((name.title(), url))

        # Creates a SQLite database

        with sqlite3.connect('pokemon.db') as con:
            cur = con.cursor()
            cur.execute('''
                        CREATE TABLE IF NOT EXISTS pokemon(name TEXT, url TEXT)
                        ''')
            cur.execute('DELETE FROM pokemon')
            cur.executemany('INSERT INTO pokemon VALUES(?, ?)', string)
            con.commit()

    # If request is denied, it will print an error message and exit the program.
    except:
        print("Access denied. Please check your internet connection or turn off your VPN. Press any key to exit.")
        input()
        exit()