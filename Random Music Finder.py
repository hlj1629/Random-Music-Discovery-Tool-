import random
import json
import requests

genre = ["pop", "rock", "hip-hop", "soul", "jazz", "blues", "country", "classical"]
rand_genre = random.choice(genre)

while True:
    print("Welcome! Pick a song by:")
    print("1. Artists Name")
    print("2. Genre")
    print("3. Random")
    print("4. Exit")
    
    choice = input("Enter your input:")

    if choice == "1":
        arts_input = input("Enter desired artist: ")
        search_artist = requests.get(f"https://musicbrainz.org/ws/2/recording?query=artist:{arts_input}&limit=50&fmt=json")
        artist_data = search_artist.json()

        if len(artist_data["recordings"]) == 0:
            print("\nArtist not found; Try again.\n")
        else:
            rand = random.randint(0, len(artist_data["recordings"]) - 1)
            print(f"\nArtist: {artist_data["recordings"][rand]["artist-credit"][0]["name"]}")
            print(f"Title: {artist_data["recordings"][rand]["title"]}\n")

    elif choice == "2":
        genre_input = input("Enter desired genre: ")
        search_genre = requests.get(f"https://musicbrainz.org/ws/2/recording?query=tag:{genre_input}&limit=50&fmt=json")
        genre_data = search_genre.json()

        if len(genre_data["recordings"]) == 0:
            print("Genre not found; Try again.")
        else:
            rand = random.randint(0, len(genre_data["recordings"]) - 1)
            print(f"\nArtist: {genre_data["recordings"][rand]["artist-credit"][0]["name"]}")
            print(f"Title: {genre_data["recordings"][rand]["title"]}\n")

    elif choice == "3":
        search_genre = requests.get(f"https://musicbrainz.org/ws/2/recording?query=tag:{rand_genre}&limit=50&fmt=json")
        genre_data = search_genre.json()

        rand = random.randint(0, len(genre_data["recordings"]) - 1)
        print(f"\nThe random genre is: {rand_genre}")
        print(f"Artist: {genre_data["recordings"][rand]["artist-credit"][0]["name"]}")
        print(f"Title: {genre_data["recordings"][rand]["title"]}\n")

    elif choice == "4":
        break

    else:
        print("Invalid input!")


""" 
Day 1: Get the API call working, fetch songs, print raw results
Day 2: Build the logic — random selection, genre/artist filter, clean output
Day 3: Polish — error handling, user input validation, maybe save results to a file
"""

#idea: build a structor and if by some chance someone wanted to change the api and have hes own data base, it would be possible
#if i were abled to access a site that could that gave me albums too, i could have recieaved an album name and pick a random song out of it. :(
#then ask if they want a specific album or not, something like that, playing with albums would have been fun
#generes: what kinda of music they like and stuff and by that knowledge, get the most listend but not very populer artist on one random music