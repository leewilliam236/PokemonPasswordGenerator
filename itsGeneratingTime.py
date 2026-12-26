from string import punctuation
import random
import sqlite3
import sys

# As Cilan suggested, this function will generate a random password using a random Pokemon name and a random Pokedex number.

def itsGeneratingTime(db_path):

    '''
    for loop will go through all the links in the HTML file and check if the link has a title attribute and if it contains the string
    constant called ' (Pokémon)' in it. It will add the title to the the string variable'pokedexList'.
    '''

    done = False
    listOfPasswords = []
    print("Welcome to the Pokémon Password Generator (v.0.2.0)! This program will generate a random password using a random Pokémon name and a random Pokédex number, and, if necessary, symbols. Press Enter to continue.")
    input()

    while not done:
        # Ask the user how many Pokémon they want in their password.
        num_mons = None
        while num_mons != int:
            try:
                num_mons = int(input("How many Pokémon do you want or need in your password? (Press Enter to continue): "))
                break
            except ValueError:
                print("Invalid entry. Please enter a valid number.")

        # Connect to the database and get a random Pokémon name and a random Pokédex number.
        with sqlite3.connect(db_path) as con:
            cur = con.cursor()
            cur.execute(f'''SELECT COUNT(*)
                            FROM pokemon;''')
            row_count = cur.fetchone()[0]
            con.commit()
            cur.execute(f'''SELECT name
                            FROM pokemon 
                            ORDER BY RANDOM() 
                            LIMIT {num_mons};''')
            pokemon_data = cur.fetchall()
            con.commit()
            cur.close()

        string: str = ''
        for row in pokemon_data:
            string += row[0] + str(random.randint(0, row_count)) + punctuation[random.randint(0, len(punctuation))]
        print(string)
        listOfPasswords.append(string)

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