# 🎵 Spotify Playlist Maker

A Python-based Spotify application that allows users to search songs, create personal playlists, add selected songs, and view their playlists using the Spotify Web API.

## 🚀 Features

- Spotify account authentication using OAuth 2.0.
- Search songs by song name or artist.
- Display song names and artists.
- Create private Spotify playlists.
- Add multiple selected songs to playlists.
- View created Spotify playlists and their URLs.
- Secure API credentials using environment variables.

## 🛠️ Technologies Used

- Python
- Spotipy
- Spotify Web API
- OAuth 2.0
- python-dotenv

## 📂 Project Structure

```text
project-28_spotify_playlist_maker/
│
├── screenshots/
│   ├── search_songs.png
│   ├── create_playlist.png
│   ├── add_songs.png
│   ├── view_playlists.png
│   ├── spotify_playlist_1.png
│   └── spotify_playlist_2.png
│
├── main.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

### 2. Navigate to the project directory

```bash
cd Python-Projects/project-28_spotify_playlist_maker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Spotify API credentials

Create a `.env` file:

```env
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

Create an application in the Spotify Developer Dashboard and configure the same redirect URI.

**Important:** Never upload or share your `.env` file or Spotify Client Secret.

### 7. Run the application

```bash
python main.py
```

## 📸 Application Screenshots

### 1. Search Songs

![Search Songs](screenshots/search_songs.png)

### 2. Create Playlist

![Create Playlist](screenshots/create_playlist.png)

### 3. Add Songs to Playlist

![Add Songs](screenshots/add_songs.png)

### 4. View My Playlists

![View Playlists](screenshots/view_playlists.png)

## 🎧 Spotify Application Output

### Playlist 1

![Spotify Playlist 1](screenshots/spotify_playlist_1.png)

### Playlist 2

![Spotify Playlist 2](screenshots/spotify_playlist_2.png)

## 🔄 How It Works

1. Connects to Spotify using OAuth authentication.
2. Searches for songs using the Spotify Web API.
3. Displays matching songs and artists.
4. Creates a private playlist.
5. Adds selected songs to the playlist.
6. Displays the user's playlists and Spotify links.

## 🔐 Security

- API credentials are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- Virtual environment and cache files are excluded from version control.
- Spotify OAuth is used for account authorization.

## 👨‍💻 Author

**T Revanth**

- GitHub: [trevanth120-collab](https://github.com/trevanth120-collab)
- LinkedIn: [thokalarevanth](https://linkedin.com/in/thokalarevanth)