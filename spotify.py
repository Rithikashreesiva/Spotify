from spotipy.oauth2 import SpotifyClientCredentials
import spotipy
import pandas as pd
import matplotlib.pyplot as plt
import re

#set up Client Credentials
sp=spotipy.Spotify(auth_manager=SpotifyClientCredentials(client_id='497349af17874ae89db34528e39f3a03',
            client_secret='9c4a218f284f45528e36f7849cf1e058'))

#full track url
track_url="https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp"

#extact track ID directly from URL using regex
track_id=re.search(r'track/([a-zA-Z0-9]+)',track_url).group(1)

#fetch track details
track=sp.track(track_id)
print(track)

#extract metadata
track_data={ 'Track Name':track['name'],
             'Artist': track['artists'][0]['name'],
             'Album':track['album']['name'],
             'Popularity':track['popularity'],
             'Duration (minutes)': track['duration_ms']/60000
}

#display metadata
print(f"\nTrack Name: {track_data['Track Name']}")
print(f"\nArtist: {track_data['Artist']}")
print(f"\nAlbum: {track_data['Album']}")
print(f"\nPopularity: {track_data['Popularity']}")
print(f"\nDuration: {track_data['Duration (minutes)']:.2f}minutes")

#convert metadata to dataframe
df=pd.DataFrame([track_data])
print("\nTrack data as Dataframe:")
print(df)

#save metadata to csv
df.to_csv('spotify_track_data.csv',index=False)

#visualize track data
features = ['Popularity','Duration (minutes)']
values= [track_data['Popularity'],track_data['Duration (minutes)']]

plt.figure(figsize=(8,5))
plt.bar(features, values, color='skyblue', edgecolor='black')
plt.title(f"Track Metadata for '{track_data['Track Name']}")
plt.ylabel('Value')
plt.show()