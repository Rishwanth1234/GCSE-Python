# This program allows the user to add a song and displays different parts of a playlist
songs = ["Sunrise", "Rain", "Ocean", "Skyline", "Echo"]

new_song = input("New first song: ")

songs.insert(0, new_song)

print(songs[-1])

print(songs[1:4])

songs[2] = "Skyline"

print(songs)