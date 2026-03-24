import lyricsgenius
import pandas as pd
import time

GENIUS_ACCESS_TOKEN = "9_mnZOzjMQ87OuAlx-Wm9bUeV7VJCwYEcPDYtoYGKGMcBZoTNDHnAEqi54xpVEU4"
genius = lyricsgenius.Genius(GENIUS_ACCESS_TOKEN)
genius.remove_section_headers = True
genius.skip_non_songs = True
genius.excluded_terms = ["(Remix)", "(Live)"]

data = []
techno_artists = [
    "Charlotte de Witte", "Amelie Lens", "Adam Beyer", "Carl Cox",
    "Nina Kraviz", "Richie Hawtin", "Joseph Capriati", "Dax J",
    "Reinier Zonneveld"
]

for artist in techno_artists:
    try:
        artist_obj = genius.search_artist(artist, max_songs=10, sort="popularity")
        for song in artist_obj.songs:
            data.append({
                'artist_name': song.artist,
                'track_name': song.title,
                'release_date': '',  # not always available
                'genre': 'techno',
                'lyrics': song.lyrics
            })
            time.sleep(1)
    except Exception as e:
        print(f"Skipped {artist} due to error: {e}")

df = pd.DataFrame(data)
df.to_csv("techno_lyrics.csv", index=False)
print(f"Saved CSV with {len(df)} tracks")