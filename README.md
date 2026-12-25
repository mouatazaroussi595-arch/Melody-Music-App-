# Melody Music Player 🎵

Melody is a beginner-friendly desktop music player made with **Python**.
It uses **Tkinter** for the graphical user interface and **Pygame** for audio playback.

## Features

- Add MP3, WAV and OGG audio files from your computer.
- Display the selected music in a playlist.
- Play, pause and resume music.
- Play the next or previous song.
- Double-click a song in the playlist to play it.
- Adjust the volume.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Creates the desktop interface |
| Pygame | Loads and plays audio files |
| GitHub | Stores and shares the source code |

## Requirements

- Python 3.9 or newer
- pip
- A computer with an audio output device

Tkinter is included with most standard Python installations. On some Linux distributions,
it may need to be installed separately (for example, `python3-tk`).

## Installation

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
python main.py
```

Click **Add Music**, choose audio files from your computer, and use the player controls.

## Project structure

```text
Melody-Music-App/
├── main.py
├── requirements.txt
├── README.md
├── EXPLANATION.md
└── .gitignore
```

## How the algorithm works

1. Start the application and create the window.
2. Wait for the user to add audio files.
3. Store each selected file path in the playlist.
4. When Play is clicked, load and play the selected file.
5. When Pause or Resume is clicked, change the playback state.
6. When Next or Previous is clicked, calculate the new playlist index and play that song.
7. When the application closes, stop the music and close the audio mixer.

## Limitations and future improvements

This is a local desktop music player. It does not stream music from the internet.
Possible future improvements include a search feature, playback progress bar, automatic
play-next when a song ends, saved playlists and a web version.

## Author

Created as a graduation project.

**Note:** Only add audio files that you own or are allowed to use. Music files are selected
from the user's computer and are not included in this repository.
