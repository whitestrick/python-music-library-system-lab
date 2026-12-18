class Song:
    """A song in the music library. Library-wide statistics are kept on the class."""

    # Class attributes are shared by every Song, so they describe the whole library
    count = 0
    genres = []
    artists = []
    genre_count = {}

    # The tests call this artist_count and the lab text calls it artists_count,
    # so both names point to the same dictionary
    artist_count = {}
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
