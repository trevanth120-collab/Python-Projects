
import os
import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI")

SCOPE = (
    "playlist-modify-public "
    "playlist-modify-private "
    "playlist-read-private"
)


def connect_spotify():
    if not CLIENT_ID or not CLIENT_SECRET or not REDIRECT_URI:
        print("Spotify credentials missing. Check your .env file.")
        return None

    try:
        auth_manager = SpotifyOAuth(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            redirect_uri=REDIRECT_URI,
            scope=SCOPE,
            open_browser=True
        )

        spotify = spotipy.Spotify(auth_manager=auth_manager)
        user = spotify.current_user()

        print(
            f"\nConnected successfully as "
            f"{user.get('display_name', 'Spotify User')}!"
        )

        return spotify

    except Exception as error:
        print(f"Spotify connection failed: {error}")
        return None


def search_songs(spotify):
    query = input("\nEnter song or artist name: ").strip()

    if not query:
        print("Search cannot be empty.")
        return None

    try:
        results = spotify.search(
            q=query,
            type="track",
            limit=10
        )

        tracks = results.get("tracks", {}).get("items", [])

        if not tracks:
            print("No songs found.")
            return None

        print("\n========== SEARCH RESULTS ==========")

        for index, track in enumerate(tracks, start=1):
            artists = ", ".join(
                artist["name"] for artist in track.get("artists", [])
            )

            print(f"{index}. {track['name']} - {artists}")

        return tracks

    except Exception as error:
        print(f"Song search failed: {error}")
        return None


def create_playlist(spotify):
    name = input("\nEnter playlist name: ").strip()

    if not name:
        print("Playlist name cannot be empty.")
        return None

    description = input("Enter playlist description: ").strip()

    try:
        playlist = spotify._post(
            "me/playlists",
            payload={
                "name": name,
                "description": description,
                "public": False
            }
        )

        print("\nPlaylist created successfully!")
        print("Playlist:", playlist["name"])
        print("Playlist ID:", playlist["id"])
        print("Spotify URL:", playlist["external_urls"]["spotify"])

        return playlist["id"]

    except Exception as error:
        print(f"Playlist creation failed: {error}")
        return None


def add_songs(spotify):
    playlist_id = input("\nEnter playlist ID: ").strip()

    if not playlist_id:
        print("Playlist ID cannot be empty.")
        return

    tracks = search_songs(spotify)

    if not tracks:
        return

    try:
        selected = input(
            "\nEnter song numbers separated by commas: "
        )

        indexes = [
            int(number.strip()) - 1
            for number in selected.split(",")
        ]

        if not indexes:
            print("Select at least one song.")
            return

        if any(index < 0 or index >= len(tracks) for index in indexes):
            print("Invalid song selection.")
            return

        track_uris = list(dict.fromkeys(
            tracks[index]["uri"] for index in indexes
        ))

        spotify._post(
            f"playlists/{playlist_id}/items",
            payload={"uris": track_uris}
        )

        print(f"\nSuccessfully added {len(track_uris)} song(s)!")

    except ValueError:
        print("Please enter valid song numbers.")

    except Exception as error:
        print(f"Could not add songs: {error}")


def view_playlists(spotify):
    try:
        playlists = spotify.current_user_playlists(limit=50)

        print("\n========== YOUR PLAYLISTS ==========")

        playlist_items = playlists.get("items", [])

        if not playlist_items:
            print("No playlists found.")
            return

        for index, playlist in enumerate(playlist_items, start=1):

            print(f"\n{index}. {playlist.get('name', 'Unknown')}")
            print("Playlist ID:", playlist.get("id", "N/A"))

            # Avoid deprecated playlist tracks field.
            print("Songs: Open playlist on Spotify to view")

            external_urls = playlist.get("external_urls", {})

            print(
                "URL:",
                external_urls.get("spotify", "N/A")
            )

    except Exception as error:
        print(f"Could not load playlists: {error}")


def main():
    print("========== SPOTIFY PLAYLIST MAKER ==========")

    spotify = connect_spotify()

    if not spotify:
        return

    while True:
        print("\n1. Search Songs")
        print("2. Create Playlist")
        print("3. Add Songs to Playlist")
        print("4. View My Playlists")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            search_songs(spotify)

        elif choice == "2":
            create_playlist(spotify)

        elif choice == "3":
            add_songs(spotify)

        elif choice == "4":
            view_playlists(spotify)

        elif choice == "5":
            print("Thank you for using Spotify Playlist Maker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
