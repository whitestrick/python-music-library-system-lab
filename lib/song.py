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

        # Called on Song itself, so a subclass can never shadow the shared counters
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1

        # The tests swap in a new artist_count dictionary, so point the lab's name at it again
        cls.artists_count = cls.artist_count
