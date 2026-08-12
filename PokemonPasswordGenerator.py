'''
The Pokemon Password Generator
By: William Lee (aka @leewilliam236)
'''

from pdb import main
from bs4 import BeautifulSoup
from random import randint
import pandas as pd, requests
from string import punctuation

# This function scrapes the National Pokédex from Bulbapedia and puts it in a list.
def request2scrape():
    r = requests.get("https://bulbapedia.bulbagarden.net/wiki/List_of_Pokémon_by_National_Pokédex_number")
    # If request is denied, it will print an error message and exit the program.
    if r.status_code == 403:
        print("Access denied. Please check your internet connection or turn off your VPN. Press any key to exit.")
        input()
        exit()
    # If request is successful, it will scrape the National Pokédex from Bulbapedia and put it in a list.
    else:
        # Opens the file in write mode with UTF-8 encoding
        soup = BeautifulSoup(r.text, 'html.parser')

        # Get the pokemon names from the HTML file and put it in a list.
        pokedexList = []

        '''
        for loop will go through all the links in the HTML file and check if the link has a title attribute and if it contains the string
        constant called ' (Pokémon)' in it. It will add the title to the the string variable'pokedexList'.
        '''

        for link in soup.find_all('a'):
            if link.get('title') is not None and ' (Pokémon)' in link.get('title') and link.parent.name == 'td':
                pokedexList.append(str(link.get('title')).replace(' (Pokémon)', ''))

        # Passes the list of all Pokémon from the National Pokedex to the password generation function.
        itsGeneratingTime(pokedexList)

# The password generation function. Guess which character would say something like this! (Hint: It's a one of the main protagonists of the TV series!)
def itsGeneratingTime(nationalPokedex):  
    done = False
    listOfPasswords = []
    print("Welcome to the Pokémon Password Generator (v.0.1.0)! This program will generate a random password using a random Pokémon name and a random Pokédex number, and, if necessary, symbols. Press Enter to continue.")
    input()

    while not done:
        # Ask the user how many characters they want in their password.
        num_chars = None
        while num_chars != int:
            try:
                num_chars = int(input("How many characters at least want or need in your password? (Press Enter to continue): "))
                break
            except ValueError:
                print("Invalid entry. Please enter a valid number.")

        # Removes duplicates from the list.
        nationalPokedex = list(dict.fromkeys(nationalPokedex))

        # Puts list an dataframe and adds an index to it.
        pokedex = pd.DataFrame(nationalPokedex, columns=['Pokémon'])
        pokedex.index += 1  # Start index at 1 instead of 0

        # Generates a random password using a random Pokémon name and a random National Pokédex number.
        password = pokedex["Pokémon"][randint(1, len(pokedex))] + str(randint(1, len(pokedex)))
        symbols = punctuation

        # If the password is not long enough, it will add random symbols to the end of the password until it is long enough.
        while len(password) < num_chars:
            password += symbols[randint(0, len(symbols) - 1)]

        # Print the password to the application, and add it to the list of passwords.    
        print(password)
        listOfPasswords.append(password)

        # Ask the user if they want to generate another password. If they say no, it will write all the passwords to a text file and exit the program.
        
        yesOrNo = None
        while yesOrNo != 'n':
            yesOrNo = str(input("Would you like to generate another password? (y/n): ").lower())
            if yesOrNo == 'n':
                with open("pokemon_passwords.txt", "w", encoding="utf-8") as file:
                    for pwd in listOfPasswords:
                        file.write(pwd + "\n")
                print("Thank you for using the Pokémon Password Generator! All your passwords have been saved to 'pokemon_passwords.txt'. Press any key to exit!")
                input()
                done = True
            elif yesOrNo == 'y':
                break
            else:
                print("Invalid entry. Please enter 'y' or 'n'.")

def main():
    try:
        request2scrape()
    except Exception as e:
        print(f"Error occurred while writing to file: {e}")

if __name__ == "__main__":
    main()