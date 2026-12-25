# Melody Music Player — Code Explanation

This document explains the Python project in simple English. It can help you prepare
for your graduation-project presentation.

## 1. Imports

```python
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
```

- `os` helps us get the file name from a full file path.
- `tkinter` creates the desktop window and its buttons, labels and playlist.
- `filedialog` opens a window to choose music files.
- `messagebox` displays information and error messages.
- `pygame` loads and plays audio.

## 2. The class

`class MelodyMusicPlayer:` groups the application's data and functions in one place.
This makes the program easier to organize.

## 3. Initialization and variables

Inside `__init__`, we create the window and initialize the audio mixer.

- `self.playlist` is a list containing the full paths of music files.
- `self.current_song` stores the index of the current song.
- `self.is_paused` remembers whether the current song is paused.

An index is a position in a list. Python list indexes start at zero.

## 4. build_interface()

This function creates the visual interface:
- the application title;
- the current-song label;
- the playlist;
- Add Music, Play, Pause, Resume, Next and Previous buttons;
- the volume slider.

A button's `command` tells Tkinter which function to call when the user clicks it.

## 5. add_music()

`filedialog.askopenfilenames()` lets the user select one or more audio files.
The `for` loop visits each selected file. The program adds its path to `self.playlist`
and displays only its file name in the listbox.

## 6. play_music() and play_song_at_index()

`play_music()` checks that the playlist is not empty. If the user selected a playlist item,
it uses that item's index.

`play_song_at_index(index)`:
1. checks that there are songs;
2. uses modulo (`%`) to keep the index inside the playlist;
3. loads the selected audio file with `pygame.mixer.music.load()`;
4. starts playback with `pygame.mixer.music.play()`;
5. updates the song name on the screen.

## 7. Pause and Resume

- `pygame.mixer.music.pause()` pauses playback.
- `pygame.mixer.music.unpause()` continues playback.

The variable `self.is_paused` records the pause state so the application knows whether
Resume should be available.

## 8. Next and Previous

Next uses:

```python
next_index = (self.current_song + 1) % len(self.playlist)
```

Previous uses:

```python
previous_index = (self.current_song - 1) % len(self.playlist)
```

The modulo operator `%` makes the playlist loop around. For example, pressing Next on
the last song returns to the first song.

## 9. Volume

The Tkinter slider gives a number from 0 to 100. Pygame expects a number from 0.0 to 1.0,
so the program divides the slider value by 100.

## 10. Closing the application

`close_application()` stops the music, closes the Pygame mixer and destroys the window.
This releases the audio resources cleanly.

## 11. Main program

```python
if __name__ == "__main__":
    window = tk.Tk()
    app = MelodyMusicPlayer(window)
    window.mainloop()
```

This creates the main window, creates the music-player object and starts Tkinter's event
loop. `mainloop()` keeps the window open and waits for user actions.

---

# Algorithm (pseudocode)

```text
START
    Initialize the music library
    Create the application window
    Create an empty playlist

    WHILE the application is open
        WAIT for a user action

        IF the user chooses Add Music
            Select audio files
            Add file paths to the playlist
        ELSE IF the user chooses Play
            Load and play the selected song
        ELSE IF the user chooses Pause
            Pause the music
        ELSE IF the user chooses Resume
            Continue the music
        ELSE IF the user chooses Next
            Move to the next playlist index
            Play that song
        ELSE IF the user chooses Previous
            Move to the previous playlist index
            Play that song
        ELSE IF the user changes volume
            Update the volume
        END IF
    END WHILE

    Stop music and close the audio system
END
```

# Presentation vocabulary

| Term | Simple meaning |
|---|---|
| Variable | A named place to store information |
| List | A collection of items |
| Function | A reusable block of code |
| Class | A structure that groups data and functions |
| Index | The position of an item in a list |
| Event | An action, such as clicking a button |
| GUI | Graphical User Interface |
| Library | Ready-made code we can use |
| Algorithm | Steps used to solve a problem |

# Questions the teacher may ask

**Q: Why did you choose Python?**  
A: Python is easy to read and useful for learning programming.

**Q: What is Tkinter?**  
A: Tkinter is a Python library used to create graphical desktop applications.

**Q: What is Pygame used for?**  
A: Pygame is used here to load and play audio files.

**Q: What is a playlist?**  
A: A playlist is a list of music files that the user added.

**Q: What does the modulo operator do in Next and Previous?**  
A: It keeps the song index inside the playlist and lets the playlist loop.

**Q: Is this an online music streaming application?**  
A: No. This version plays audio files stored on the user's computer.

**Q: What would you improve in the future?**  
A: I would add a search function, a progress bar, saved playlists and a web version.
