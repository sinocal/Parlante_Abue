import os
import random
import subprocess

# Ruta a la carpeta de música (cambiar según sea necesario)
music_path = "/home/sinocal/Music"  # Ejemplo: "/home/pi/music"

# Obtener lista de álbumes (carpetas)
albums = [d for d in os.listdir(music_path) if os.path.isdir(os.path.join(music_path, d))]

# Aleatorizar el orden de los álbumes
random.shuffle(albums)

# Función para reproducir un álbum
def play_album(album_path):
    # Obtener lista de canciones (archivos de audio)
    songs = [f for f in os.listdir(album_path) if f.lower().endswith(('.mp3', '.wav', '.flac', '.ogg'))]
    # Aleatorizar el orden de las canciones
    random.shuffle(songs)
    for song in songs:
        song_path = os.path.join(album_path, song)
        print(f"Reproduciendo: {song_path}")
        # Usar mpv para reproducir la canción
        subprocess.run(['mpv', '--no-video', '--volume=100', '--audio-device=alsa/plughw:2,0', song_path])

# Reproducir cada álbum en orden aleatorio
for album in albums:
    album_path = os.path.join(music_path, album)
    play_album(album_path)