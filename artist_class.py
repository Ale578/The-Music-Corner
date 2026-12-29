import sys, requests

#from project import check_if_artist_already_followed

class Artist:

    def check_valid_artist(self, user_input):
        """
        Checks if user_input is an artist on ITunes and returns the artist's name, id and genre .

        :param user_input: potential artist name
        :type user_input: str
        :raise TypeError: If user_input is not a str

        :return: The artist's name
        :rtype: str
        :return: The artist_id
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
                user_input = input("\nArtist: ").strip()
    

    def find_artist_latest_track(self, artist_id):
        """
        Finds artist's newest song on ITunes and returns the songs name. Makes a list with artist's 20 newest songs(ascending)
        and iterates until it finds a track that is streamable and that doesn't have a "collectionArtistName" key. 
        It returns the track and its URL and if no track is found, it lets the user know and returns "none" for the track and URL.

        :param artist_id: artist's ITunes id
        :type artist_id: str

        :return: newest song's name or "none"
        :rtype: str
        :return: newest song's URL or "none"
        :rtype: str
        """
        response = requests.get(f"https://itunes.apple.com/lookup?id={artist_id}&entity=song&limit=50&sort=recent")
        data = response.json()

        # If new song is found
        for track in data["results"]:
            if not "collectionArtistName" in track and track["wrapperType"] == "track"  and track["isStreamable"] == True:
                return track["trackName"], track["trackViewUrl"]
            
        # If new song is not found
        print(f"\nTheir latest song wasn't found but here is their page: {track["artistViewUrl"]}")
        return "none", "none"


    def __init__(self, artist_name):
        
        # Initialize the artist's name, id and genre

        self.name, self.id, self.genre = self.check_valid_artist(artist_name)

        # Initialize artist's latest track and its URL

        self.latest_track, self.latest_track_URL = self.find_artist_latest_track(self.id)
    

    










def main():
    artist = Artist("Bladee")

    print(artist.name)
    print(artist.id)
    print(artist.genre)
    print(artist.latest_track)
    print(artist.latest_track_URL)

    artist.id = "12345"

    print(artist.id)

if __name__ == "__main__":
    main()



    
