class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song.lower() in [name.lower() for name in self.songs]


songs = Playlist(["Yellow", "Hello", "Thunder"])
print(len(songs), "songs")
print("yellow" in songs)
print("Africa" in songs)
