"""
Melody Music Player
A beginner-friendly desktop music player built with Python, Tkinter and Pygame.

Run:
    python main.py

Supported formats depend on your Pygame installation; MP3, WAV and OGG
are commonly supported.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame


class MelodyMusicPlayer:
    """Controls the Melody window, playlist and audio playback."""

    def __init__(self, root):
        self.root = root
        self.root.title("Melody Music Player")
        self.root.geometry("620x680")
        self.root.minsize(560, 620)
        self.root.configure(bg="#171727")

        # Application data
        self.playlist = []          # Full file paths for the songs
        self.current_song = 0        # Index of the selected song
        self.is_paused = False

        # Start the Pygame audio mixer
        try:
            pygame.mixer.init()
        except pygame.error as error:
            messagebox.showerror(
                "Audio initialization error",
                f"Pygame could not start the audio system:\n{error}"
            )

        self.build_interface()
        self.root.protocol("WM_DELETE_WINDOW", self.close_application)

    def build_interface(self):
        """Create all labels, playlist widgets, buttons and volume control."""

        title = tk.Label(
            self.root,
            text="MELODY  ♫",
            font=("Arial", 30, "bold"),
            fg="#a78bfa",
            bg="#171727"
        )
        title.pack(pady=(24, 4))

        subtitle = tk.Label(
            self.root,
            text="Your music, your world",
            font=("Arial", 12),
            fg="#d1d5db",
            bg="#171727"
        )
        subtitle.pack(pady=(0, 18))

        self.song_label = tk.Label(
            self.root,
            text="No song selected",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#171727",
            wraplength=540
        )
        self.song_label.pack(pady=10)

        playlist_title = tk.Label(
            self.root,
            text="YOUR PLAYLIST",
            font=("Arial", 11, "bold"),
            fg="#c4b5fd",
            bg="#171727"
        )
        playlist_title.pack(pady=(12, 6))

        list_frame = tk.Frame(self.root, bg="#171727")
        list_frame.pack(padx=28, fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        self.song_list = tk.Listbox(
            list_frame,
            height=12,
            bg="#292943",
            fg="white",
            selectbackground="#7c3aed",
            selectforeground="white",
            font=("Arial", 11),
            relief="flat",
            activestyle="none",
            yscrollcommand=scrollbar.set
        )
        self.song_list.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.song_list.yview)

        # Double-clicking a playlist item plays that song
        self.song_list.bind("<Double-Button-1>", self.select_song)

        add_button = tk.Button(
            self.root,
            text="+  Add Music",
            command=self.add_music,
            bg="#7c3aed",
            activebackground="#6d28d9",
            fg="white",
            activeforeground="white",
            font=("Arial", 12, "bold"),
            relief="flat",
            padx=18,
            pady=8
        )
        add_button.pack(pady=16)

        controls = tk.Frame(self.root, bg="#171727")
        controls.pack(pady=5)

        button_style = {
            "bg": "#292943",
            "activebackground": "#3f3f63",
            "fg": "white",
            "activeforeground": "white",
            "font": ("Arial", 10, "bold"),
            "relief": "flat",
            "padx": 10,
            "pady": 9
        }

        tk.Button(
            controls, text="⏮ Previous",
            command=self.previous_song, **button_style
        ).grid(row=0, column=0, padx=4)

        tk.Button(
            controls, text="▶ Play",
            command=self.play_music, **button_style
        ).grid(row=0, column=1, padx=4)

        tk.Button(
            controls, text="⏸ Pause",
            command=self.pause_music, **button_style
        ).grid(row=0, column=2, padx=4)

        tk.Button(
            controls, text="⏵ Resume",
            command=self.resume_music, **button_style
        ).grid(row=0, column=3, padx=4)

        tk.Button(
            controls, text="Next ⏭",
            command=self.next_song, **button_style
        ).grid(row=0, column=4, padx=4)

        volume_label = tk.Label(
            self.root,
            text="VOLUME",
            font=("Arial", 10, "bold"),
            fg="#c4b5fd",
            bg="#171727"
        )
        volume_label.pack(pady=(18, 2))

        self.volume_slider = tk.Scale(
            self.root,
            from_=0,
            to=100,
            orient="horizontal",
            command=self.set_volume,
            bg="#171727",
            fg="white",
            troughcolor="#7c3aed",
            highlightthickness=0,
            length=230
        )
        self.volume_slider.set(70)
        self.volume_slider.pack()

        footer = tk.Label(
            self.root,
            text="Created with Python • Tkinter • Pygame",
            font=("Arial", 9),
            fg="#a78bfa",
            bg="#171727"
        )
        footer.pack(side="bottom", pady=18)

    def add_music(self):
        """Let the user choose audio files and add them to the playlist."""
        files = filedialog.askopenfilenames(
            title="Choose music files",
            filetypes=[
                ("Audio files", "*.mp3 *.wav *.ogg"),
                ("All files", "*.*")
            ]
        )

        for file_path in files:
            if file_path not in self.playlist:
                self.playlist.append(file_path)
                self.song_list.insert(tk.END, os.path.basename(file_path))

        if files and self.playlist:
            self.song_label.config(
                text=f"{len(self.playlist)} song(s) in your playlist"
            )

    def play_music(self):
        """Load and play the selected song."""
        if not self.playlist:
            messagebox.showinfo(
                "Melody",
                "Your playlist is empty. Click Add Music first."
            )
            return

        selected = self.song_list.curselection()
        if selected:
            self.current_song = selected[0]

        self.play_song_at_index(self.current_song)

    def play_song_at_index(self, index):
        """Play the song stored at a particular playlist index."""
        if not self.playlist:
            return

        self.current_song = index % len(self.playlist)
        file_path = self.playlist[self.current_song]

        try:
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.set_volume(self.volume_slider.get() / 100)
            pygame.mixer.music.play()
            self.is_paused = False
            self.update_song_display()
        except (pygame.error, OSError) as error:
            messagebox.showerror(
                "Cannot play this file",
                f"Could not play:\n{file_path}\n\nDetails: {error}"
            )

    def pause_music(self):
        """Pause the currently playing song."""
        if pygame.mixer.get_init() and pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
            self.is_paused = True

    def resume_music(self):
        """Continue a song that has been paused."""
        if pygame.mixer.get_init() and self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False

    def next_song(self):
        """Move forward one song; wrap to the first song at the end."""
        if self.playlist:
            next_index = (self.current_song + 1) % len(self.playlist)
            self.play_song_at_index(next_index)

    def previous_song(self):
        """Move backward one song; wrap to the last song at the start."""
        if self.playlist:
            previous_index = (self.current_song - 1) % len(self.playlist)
            self.play_song_at_index(previous_index)

    def select_song(self, event):
        """Play the song that the user double-clicks in the playlist."""
        selection = self.song_list.curselection()
        if selection:
            self.play_song_at_index(selection[0])

    def set_volume(self, value):
        """Set the audio volume. Pygame expects a value from 0.0 to 1.0."""
        if pygame.mixer.get_init():
            pygame.mixer.music.set_volume(float(value) / 100)

    def update_song_display(self):
        """Show the current song name and highlight it in the playlist."""
        file_path = self.playlist[self.current_song]
        self.song_label.config(text=os.path.basename(file_path))
        self.song_list.selection_clear(0, tk.END)
        self.song_list.selection_set(self.current_song)
        self.song_list.activate(self.current_song)

    def close_application(self):
        """Stop audio and close the application safely."""
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = MelodyMusicPlayer(window)
    window.mainloop()
