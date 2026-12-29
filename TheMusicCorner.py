import csv, sys, requests, os, colorama

from colorama import Fore
colorama.init(autoreset=True)

def main():

# 1. Check if any followed artist has released a new song and let user know
    print(Fore.BLUE + "\nWelcome to The Music Corner! You can follow new artists or browse your followed artists to stay up-to-date with the latest releases.")

    artists_with_new_releases = find_which_artists_have_new_releases()

    # Show new releases from followed artists
    if artists_with_new_releases != []:
        print(Fore.GREEN + "\nThere are new releases from your followed artists!")
        for artist in artists_with_new_releases:
            view_followed_artist(artist)

    # Let the user know that there are no new releases from followed artists
    else:
        print(Fore.LIGHTRED_EX + "\nThere are no new releases from your followed artists.")

    while True:

        print("\nMAIN MENU")

        print("\n\tf - to follow an artist")
        print("\n\tv - to view the artists you follow")
        print("\n\tq - to quit")
        
        user_input = input("\nInput: ").strip()

# 2. Follow an artist
        if user_input == "f":

            while True:

                if user_input == "f":
        
                    user_input = input("\nArtist you want to follow: ").strip()

                    artist_name, artist_id, artist_genre = check_new_artist_valid(user_input)

                    artist_latest_track, artist_latest_track_URL = find_artist_latest_track(artist_id)

                    follow_artist(artist_name, artist_id, artist_genre, artist_latest_track, artist_latest_track_URL)
                    
                    view_followed_artist(artist_name)

                print("\nMENU")

                print("\n\tf - to follow an artist")
                print("\n\tb - to go back")
                print("\n\tq - to quit")

                user_input = input("\nInput: ").strip()

                if user_input == "f":
                    pass

                elif user_input == "b":
                    break

                elif user_input == "q":
                    sys.exit("\nThank you for using my program! I hope you found it useful.\nIf you have any feedback or suggestions for improvement, please don't hesitate to reach out.\n")
                else:
                    print(Fore.RED + "\nIncorrect input please try again.")
                    #reprompt user


# 3. View followed artists
        elif user_input == "v":     

            print_followed_artists()
            print("\nMENU")

            print("\n\tv to view an artist you follow")
            print("\n\tu to unfollow an artist")
            print("\n\tb - to go back")
            print("\n\tq - to quit")

            while True:

                user_input = input("\nInput: ").strip()
                
# 3.1 View an artist                
                if user_input == "v":

                    followed_artist_name = input("\nArtist you want to view: ")

                    view_followed_artist(followed_artist_name)

# 3.2 Unfollow an artist
                elif user_input == "u":
                    
                    artist_to_unfollow_name = input("\nArtist you want to unfollow: ")

                    if check_artist_already_followed(artist_to_unfollow_name):

                        unfollow_artist(artist_to_unfollow_name)

                        print_followed_artists()

                        print("\nMENU")

                        print("\n\tv to view an artist you follow")
                        print("\n\tu to unfollow an artist")
                        print("\n\tb - to go back")
                        print("\n\tq - to quit")
                    
                    else: # If artist isn't followed
                        print(Fore.RED + f"\nYou don't follow {artist_to_unfollow_name}")

                elif user_input == "b":
                    break

                elif user_input == "q":
                    sys.exit("\nThank you for using my program! I hope you found it useful.\nIf you have any feedback or suggestions for improvement, please don't hesitate to reach out.\n")
                else:
                    print(Fore.RED + "\nIncorrect input please try again.")
               
        elif user_input == "q":
            sys.exit("\nThank you for using my program! I hope you found it useful.\nIf you have any feedback or suggestions for improvement, please don't hesitate to reach out.\n")
        else:
            print(Fore.RED + "\nIncorrect input please try again.")


# 1. Check if any followed artist has released a new song and let user know
def find_which_artists_have_new_releases():
    """
    Finds which artists have new releases by comparing for each artist in followed_artists.csv:
    the artist's latest track URL in followed_artists.csv and the latest track URL in the ITunes API.
    If the URLs don't match, it means that the artist has released a new track and their name is therefore appended to artists_with_new_releases list.
    After checking for each followed artist, the list is then returned.

    *note: 
        the find_artist_latest_track function will return none if no tracks meet the requirements of the function. 
        To avoid appending the name of an artist with no new song, artist_latest_track must not equal 'none'.

    :return: list of the names of the artists with new releases since the last time the program was run (specifically this function was run).
    :rtype: list
    """    
    with open("followed_artists.csv") as followed_artists:
        reader = csv.DictReader(followed_artists)

        # List will contain the name of every artist with a new release
        artists_with_new_releases = []

        for artist in reader:
            artist_latest_track, artist_latest_track_URL = find_artist_latest_track(artist["artist_id"])

            if artist_latest_track_URL != artist["latest_track_URL"] and artist_latest_track != "none":
                artists_with_new_releases.append(artist["artist_name"])
        return artists_with_new_releases

def find_artist_latest_track(artist_id):
    """
    Finds artist's latest track on ITunes and returns the song's name and URL. It requests from the ITunes API and list with artist's 50 newest songs(ascending)
    and iterates until it finds a track that is streamable and that doesn't have a "collectionArtistName" key(meaning that the track isn't a part of a compilation). 
    It returns the track and its URL and if no track is found, it returns "none" for both the track and URL.

    :param artist_id: artist's ITunes id
    :type artist_id: str
    
    *note: 
        Extensive search is done only if none 50 latest tracks in the ITunes API meet the functions requirements.
    
    :return: newest song's name or "none"
    :rtype: str
    :return: newest song's URL or "none"
    :rtype: str
    """
    response1 = requests.get(f"https://itunes.apple.com/lookup?id={artist_id}&entity=song&limit=50&sort=recent")
    data = response1.json()

    # Quick search(50 latest tracks)
    for track in data["results"]:
        if not "collectionArtistName" in track and track["wrapperType"] == "track"  and track["isStreamable"] == True:
            return track["trackName"], track["trackViewUrl"]
    
    # If no new song is found in Quick search do Extensive search(150 latest tracks)
    response2 = requests.get(f"https://itunes.apple.com/lookup?id={artist_id}&entity=song&limit=150&sort=recent")
    data = response2.json()
    for track in data["results"]:
        if not "collectionArtistName" in track and track["wrapperType"] == "track"  and track["isStreamable"] == True:
            return track["trackName"], track["trackViewUrl"]
    
    # If new song is not found
    return "none", "none"


# 2. Follow an artist
def check_new_artist_valid(user_input):
    """
    Checks if user_input is an artist on ITunes and returns the artist's name, id and genre .

    :param user_input: potential artist name
    :type user_input: str
    :raise TypeError: If user_input is not a str

    :return: The artist's name
    :rtype: str
    :return: The artist's id
    :rtype: str
    :return: The artist's genre
    :rtype: str
    """
    while True:
        try:
            response = requests.get(f"https://itunes.apple.com/search?entity=allArtist&attribute=allArtistTerm&term={user_input.replace(" ", "+")}")
            data = response.json()

            artist_name = user_input
            artist_id = data["results"][0]["artistId"]
            artist_genre = data["results"][0]["primaryGenreName"]

            return artist_name, str(artist_id), artist_genre
        
        except ValueError:
            sys.exit("Not a str")
        
        except IndexError:
            print(f'\n"{user_input}" was not found, please try again.')
            user_input = input("\nArtist you want to follow: ").strip()     

def check_artist_already_followed(artist_name):
    """
    Checks if the input artist_name is in the artist_name column in the followed_artists.csv file. 
    If the artist_name is on the file, it returns True else False.

    :param artist_name: artist's name on ITunes
    :type artist_name: str

    :return: True or False
    :rtype: bool
    """
    with open("followed_artists.csv", "r") as followed_artists:
        reader = csv.DictReader(followed_artists)
        for artist in reader:
            if artist_name.lower() == artist["artist_name"].lower():
                return True
        return False   
    
def follow_artist(artist_name, artist_id, artist_genre, latest_track, latest_track_URL):
    """
    If the artist is already followed, it lets the user know.
    Otherwise, it appends to the followed_artists.csv file the inputs: artist_name, artist_id, latest_track and latest_track_URL
    and lets the user know.

    :param artist_name: artist's name on ITunes
    :type artist_name: str
    :param artist_id: artist's ITunes id
    :type artist_id: str
    :param latest_track: artist's latest track on ITunes
    :type latest_track: str
    :param latest_track_URL: artist's latest track's URL on ITunes
    :type latest_track: str
    """
    if check_artist_already_followed(artist_name):
        print(Fore.RED + f"\nYou already follow {artist_name}")

    else: # If artist is not already followed
        with open("followed_artists.csv", "a") as followed_artists:
            writer = csv.DictWriter(followed_artists, fieldnames=["artist_name", "artist_id", "artist_genre", "latest_track", "latest_track_URL"])
            writer.writerow({"artist_name": artist_name, "artist_id": artist_id, "artist_genre": artist_genre, "latest_track": latest_track, "latest_track_URL": latest_track_URL})
        print(Fore.GREEN + f"\n{artist_name} was followed")
             

# 3. View followed artists
def print_followed_artists():
    """
    Prints the artist_name column from followed_artists.csv in alphabetical order.
    """
    print("\nFollowed artists:")
    list = []
    with open("followed_artists.csv", "r") as followed_artists:
        reader = csv.DictReader(followed_artists)
        print()
        for artist in reader:
            list.append(artist["artist_name"])
        for artist_name in sorted(list):
            print(artist_name)

# 3.1 View an artist  
def update_followed_artist_info(artist_name):
    """
    The input artist's row is found and the artist_name, artist_id and artist_genre values in followed_artists.csv are stored in variables with the same name.
    A new version of followed_artists.csv is created without the input artist's row.
    Finds artist's latest track on ITunes and stores it in latest_track and latest_track_URL variable.
    Appends artist_name, artist_id, artist_genre latest_track and latest_track_URL as a row in followed_artists.csv.
    
    :param artist_name: artist's name on ITunes
    :type artist_name: str
    """
    with open("followed_artists.csv", "r") as old_followed_artists:
        reader = csv.DictReader(old_followed_artists)
    
    # Save artist name, id, genre from followed_artists.csv
        for artist in reader:
            if artist_name.lower() == artist["artist_name"].lower():
                artist_id = artist["artist_id"]
                artist_genre = artist["artist_genre"]
                break

    # Remove outdated artist info in followed_artists.csv
    with open("followed_artists.csv", "r") as old_followed_artists:
        reader = csv.DictReader(old_followed_artists)
        with open("new_followed_artists.csv", "a") as new_followed_artists:
            writer = csv.DictWriter(new_followed_artists, fieldnames=["artist_name", "artist_id", "artist_genre", "latest_track", "latest_track_URL"])
            writer.writeheader()
            for artist in reader:
                if artist_name.lower() != artist["artist_name"].lower():
                    writer.writerow(artist)           
        os.remove("followed_artists.csv")
        os.rename("new_followed_artists.csv", "followed_artists.csv")

    # Find artist's latest info
        latest_track, latest_track_URL = find_artist_latest_track(artist_id)

    # Append updated artist info to followed_artists.csv
        with open("followed_artists.csv", "a") as followed_artists:
            writer = csv.DictWriter(followed_artists, fieldnames=["artist_name", "artist_id", "artist_genre", "latest_track", "latest_track_URL"])
            writer.writerow({"artist_name": artist_name, "artist_id": artist_id, "artist_genre": artist_genre, "latest_track": latest_track, "latest_track_URL": latest_track_URL})

def view_followed_artist(user_input):
    """
    If the input artist is followed, update the artist's latest track if needed 
    and print the artist's name, id, genre, lastest track and its URL.
    Otherwise, raise value error and let user know that the input artist is not followed. 

    :param artist_name: artist's name on ITunes
    :type artist_name: str
    :raise ValueError: If user_input is not a followed artist

    :return: True or False
    :rtype: bool
    """

    if check_artist_already_followed(user_input):
        artist_name = user_input
        latest_track_URL = None

     # check if artist's latest_track_URL in followed_artists.csv is up-to-date
        with open("followed_artists.csv", "r") as followed_artists:
            reader = csv.DictReader(followed_artists)
            # 
            for artist in reader:
                if artist_name.lower() == artist["artist_name"].lower():
                    latest_track, latest_track_URL = find_artist_latest_track(artist["artist_id"])
            
            # if yes: print artist's name, genre, latest track
                    if latest_track_URL == artist["latest_track_URL"]:       
                        if latest_track != "none":

                            print(f"\n\n{artist_name}")              
                            print(f"\nGenre: {artist["artist_genre"]}")
                            print("\nHere is their latest release:", latest_track, "\n\n\t" , latest_track_URL, "\n")
                            break
                        else: 
                            print(f"\n{artist_name}")
                            print(f"\nGenre: {artist["artist_genre"]}")
                            print(f"\nTheir latest song wasn't found\n")
                            break

            # else: 
                    else:
                # update artist info in followed_artists.csv
                        update_followed_artist_info(artist_name)

                # Print artist's name, genre, latest track    
                    print(f"\n\n{artist_name}")
                    print(f"\nGenre: {artist["artist_genre"]}")
                    print("\nHere is their latest release:", latest_track, "\n\n" , latest_track_URL, "\n")
                    break
    
    else: 
        print(Fore.RED + f'"{user_input}" is not followed')

# 3.2 Unfollow an artist
def unfollow_artist(artist_name):
    """
    Reads followed_artists.csv, copies onto new_followed_artists.csv each line
    except for the line with the input artist_name. 
    followed_artists.csv is deleted and new_followed_artists.csv is renamed to followed_artists.csv
    and lets the user know artist was unfollowed.

    :param artist_name: artist's name on ITunes
    :type artist_name: str
    """
    
    with open("followed_artists.csv", "r") as old_followed_artists:
        reader = csv.DictReader(old_followed_artists)
        with open("new_followed_artists.csv", "a") as new_followed_artists:
            writer = csv.DictWriter(new_followed_artists, fieldnames=["artist_name", "artist_id", "artist_genre", "latest_track", "latest_track_URL"])
            writer.writeheader()
            for artist in reader:
                if artist_name.lower() != artist["artist_name"].lower():
                    writer.writerow(artist)
    os.remove("followed_artists.csv")
    os.rename("new_followed_artists.csv", "followed_artists.csv")
    print(Fore.GREEN + f"\n{artist_name} was unfollowed")


if "__main__" == __name__:
    main()