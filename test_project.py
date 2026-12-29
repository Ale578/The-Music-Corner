from project import check_new_artist_valid, find_artist_latest_track, check_artist_already_followed, follow_artist, unfollow_artist

# Remember to check if test is up to date to make sure its properly working!!!

def test_check_new_artist_valid():

    # Get artist's name, id and genre
    artist_name, artist_id, artist_genre = check_new_artist_valid("Jack Johnson")
    assert artist_name == "Jack Johnson"
    assert artist_id == "909253"
    assert artist_genre == "Rock"

def test_find_artist_latest_track():

    # Get artist's latest track and its URL
    artist_latest_track, artist_latest_track_URL = find_artist_latest_track("909253")
    assert artist_latest_track == "Rudolph The Red Nosed Reindeer" 
    assert artist_latest_track_URL == "https://music.apple.com/us/album/rudolph-the-red-nosed-reindeer/1721064538?i=1721064986&uo=4"

    
def test_check_artist_already_followed():
    
    # Test if followed artist results in True
    assert check_artist_already_followed("Porter Robinson") == True

    # Test if unfollowed artist results in False
    assert check_artist_already_followed("Sam Smith") == False


def test_follow_artist():

    # Test following a new artist
    assert follow_artist("Jack Johnson","909253", "Rock", "Rudolph The Red Nosed Reindeer", "https://music.apple.com/us/album/rudolph-the-red-nosed-reindeer/1721064538?i=1721064986&uo=4") == print(f"\nJack Johnson was followed")
    

    
    # Test attempting to follow an already followed artist
    assert follow_artist("Caroline Polachek", "385592090", "Indie Pop", "I Believe", "https://music.apple.com/us/album/i-believe-acoustic-version/1732294271?i=1732295363&uo=4") == print(f"\nYou already follow Caroline Polachek")


def test_unfollow_artist():

    # Test unfollowing an unfollowed artist
    assert unfollow_artist("Lady Gaga") == print(f"\nYou don't follow Lady Gaga")

    # Test unfollowing a followed artist
    assert unfollow_artist("Jack Johnson") == print(f"\nJack Johnson was unfollowed")







