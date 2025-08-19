class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.queue = []
        self.history = []
        self.now_playing = None
        self.paused = False

    def add_song(self, song):
        node = Node(song)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def clear_playlist(self):
        self.head = None
        self.tail = None
        self.current = None
        self.queue = []
        self.history = []
        self.now_playing = None
        self.paused = False
        print("Playlist cleared")

    def remove_song(self, title):
        node = self.head
        while node:
            if node.song.title.lower() == title.lower():
                if node.prev:
                    node.prev.next = node.next
                else:
                    self.head = node.next
                if node.next:
                    node.next.prev = node.prev
                else:
                    self.tail = node.prev
                if self.current == node:
                    self.current = node.next
                if self.now_playing == node.song:
                    self.now_playing = None
                print(f"Removed: {node.song.title} - {node.song.artist}")
                return
            node = node.next
        print("Song not found")

    def show_playlist(self):
        if not self.head:
            print("Playlist is empty")
            return
        print("Playlist:")
        node = self.head
        while node:
            print(f"{node.song.title} - {node.song.artist}")
            node = node.next

    def play(self):
        if self.paused and self.now_playing:
            self.paused = False
            print(f"Resumed: {self.now_playing.title} - {self.now_playing.artist}")
        elif self.queue:
            song = self.queue.pop(0)
            self.now_playing = song
            self.history.append(song)
            self.paused = False
            print(f"Playing (queued): {song.title} - {song.artist}")
        elif not self.current:
            self.current = self.head
            if self.current:
                self.now_playing = self.current.song
                self.history.append(self.current.song)
                self.paused = False
                print(f"Playing: {self.current.song.title} - {self.current.song.artist}")
        else:
            self.now_playing = self.current.song
            self.history.append(self.current.song)
            self.paused = False
            print(f"Playing: {self.current.song.title} - {self.current.song.artist}")

    def pause(self):
        if self.now_playing and not self.paused:
            self.paused = True
            print(f"Paused: {self.now_playing.title} - {self.now_playing.artist}")
        else:
            print("No song is currently playing or already paused")

    def next_song(self):
        if self.queue:
            self.play()
        elif self.current and self.current.next:
            self.current = self.current.next
            self.play()
        else:
            print("End of playlist")

    def prev_song(self):
        if len(self.history) > 1:
            self.history.pop()
            last = self.history.pop()
            node = self.head
            while node:
                if node.song == last:
                    self.current = node
                    break
                node = node.next
            self.play()
        else:
            print("No previous song")

    def queue_song(self, title):
        node = self.head
        while node:
            if node.song.title.lower() == title.lower():
                self.queue.append(node.song)
                print(f"Queued: {node.song.title} - {node.song.artist}")
                return
            node = node.next
        print("Song not found")

    def shuffle(self):
        songs = []
        node = self.head
        while node:
            songs.append(node.song)
            node = node.next
        if songs:
            import random
            song = random.choice(songs)
            self.queue.append(song)
            print(f"Shuffled: {song.title} - {song.artist}")

    def show_history(self):
        if not self.history:
            print("No history")
        else:
            print("History:")
            for s in self.history:
                print(f"{s.title} - {s.artist}")

    def show_now_playing(self):
        if self.now_playing:
            status = "Paused" if self.paused else "Playing"
            print(f"Now {status}: {self.now_playing.title} - {self.now_playing.artist}")
        else:
            print("No song is currently playing")

def load_playlist():
    pl = Playlist()
    pl.add_song(Song("Heartless", "Kanye West"))
    pl.add_song(Song("Starboy", "The Weeknd"))
    pl.add_song(Song("Back in Black", "AC/DC"))
    pl.add_song(Song("Come Back", "Pearl Jam"))
    pl.add_song(Song("Do I wanna Know?", "Arctic Monkeys"))
    return pl

pl = load_playlist()

while True:
    print("\n--- Music Playlist Manager ---")
    print("1. Show Playlist")
    print("2. Play/Resume")
    print("3. Pause")
    print("4. Next Song")
    print("5. Previous Song")
    print("6. Queue Song")
    print("7. Shuffle")
    print("8. Show History")
    print("9. Now Playing")
    print("10. Remove Song")
    print("11. Clear Playlist")
    print("12. Add New Song")
    print("13. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        pl.show_playlist()
    elif choice == "2":
        pl.play()
    elif choice == "3":
        pl.pause()
    elif choice == "4":
        pl.next_song()
    elif choice == "5":
        pl.prev_song()
    elif choice == "6":
        title = input("Enter song title: ")
        pl.queue_song(title)
    elif choice == "7":
        pl.shuffle()
    elif choice == "8":
        pl.show_history()
    elif choice == "9":
        pl.show_now_playing()
    elif choice == "10":
        title = input("Enter song title to remove: ")
        pl.remove_song(title)
    elif choice == "11":
        pl.clear_playlist()
    elif choice == "12":
        title = input("Enter new song title: ")
        artist = input("Enter artist: ")
        pl.add_song(Song(title, artist))
        print(f"Added: {title} - {artist}")
    elif choice == "13":
        print("Exiting...")
        break
    else:
        print("Invalid choice")
