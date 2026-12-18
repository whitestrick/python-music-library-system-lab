# Music Library System

A small Python model of a music library, built for the Moringa Inheritance, Class Attributes, and Class Methods lab. Each `Song` stores its own details, and the `Song` class keeps statistics for the whole library.

## Features

- Create a song with a name, artist and genre
- Count the total number of songs
- List every unique genre and artist
- Count how many songs each genre and each artist has

## Screenshot

![All 6 tests passing](docs/song-tests-passing.png)

## Getting started

Requirements: Python 3 and pytest.

```bash
git clone git@github.com:whitestrick/python-music-library-system-lab.git
cd python-music-library-system-lab
pip install pytest
python3 -m pytest -q
```

## Usage

Run this from the project folder:

```python
from lib.song import Song

Song("Halo", "Beyonce", "Pop")
Song("Crazy in Love", "Beyonce", "Pop")
Song("99 Problems", "Jay Z", "Rap")

print(Song.count)           # 3
print(Song.genres)          # ['Pop', 'Rap']
print(Song.artists)         # ['Beyonce', 'Jay Z']
print(Song.genre_count)     # {'Pop': 2, 'Rap': 1}
print(Song.artists_count)   # {'Beyonce': 2, 'Jay Z': 1}
```

## Class attributes

| Attribute | What it holds |
| --- | --- |
| `count` | Total number of songs created |
| `genres` | Unique genres, no duplicates |
| `artists` | Unique artists, no duplicates |
| `genre_count` | Songs per genre, for example `{"Pop": 2}` |
| `artist_count` | Songs per artist. `artists_count` is the same dictionary under the lab's name |

## Class methods

`__init__` calls all five, so every new song updates the statistics automatically.

| Method | What it does |
| --- | --- |
| `add_song_to_count()` | Adds one to `count` |
| `add_to_genres(genre)` | Adds the genre if it is new |
| `add_to_artists(artist)` | Adds the artist if it is new |
| `add_to_genre_count(genre)` | Adds one to the genre, or starts it at 1 |
| `add_to_artists_count(artist)` | Adds one to the artist, or starts it at 1 |

## Project structure

```
lib/song.py                 the Song class
lib/testing/song_test.py    the tests
docs/                       README screenshot
```
