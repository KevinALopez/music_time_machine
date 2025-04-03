from datetime import datetime
import sys
from urllib.error import HTTPError
import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

print('This time machine will get you the top 100 songs from billboard hits based on the date you input and make a '
      'youtube music playlist based on the authentication provided on the browser.json file.')
input_date = input('Input a date in the format YYYY-MM-DD :')

print(f'Process started at {datetime.now()}.')

URL = f'https://www.billboard.com/charts/hot-100/{input_date}/'
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0"
}

# Get Billboard page content.
print(f"Retrieving billboard top 100 songs of {input_date}...")
response = requests.get(URL,headers=HEADERS)

try:
    response.raise_for_status()
except HTTPError as error_message:
    sys.exit(error_message)

billboard_top100_songs = BeautifulSoup(response.text, 'html.parser')
songs = billboard_top100_songs.find_all('div', class_='o-chart-results-list-row-container')

print("Success.")

yt_music = YTMusic("browser.json")
playlist_title = f"Top 100 Billboard Hits {input_date}"
playlist_description = f'Playlist of the top 100 songs on billboard of {input_date}'
print(f"Creating playlist with title: {playlist_title} and description: {playlist_description}...")
playlistId = yt_music.create_playlist(title=playlist_title,description=playlist_description)
print("Success.")

songs_obtained = 0

for song in songs:
    song_title = song.select_one('ul li:last-child ul li:first-child h3').string.strip()
    song_artist = song.select_one('ul li:last-child ul li:first-child span').string.strip()

    print(f"Searching for song {song_title} by {song_artist}...")
    search_results = yt_music.search(query=f"{song_title} {song_artist}",filter='songs',limit=1)

    if len(search_results) > 0 :
        print("Song Found. Adding song to playlist...")
        yt_music.add_playlist_items(playlistId, [search_results[0]['videoId']])
        print("Success")
        songs_obtained += 1
    else:
        print(f"Song {song_title} by {song_artist} NOT FOUND")

print(f"New {playlist_title} added! {songs_obtained}/100 songs found.")