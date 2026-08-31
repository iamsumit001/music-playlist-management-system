import time


class SongNode:
    """Node for a circular doubly linked list."""

    def __init__(self, title, artist):
        self.title = title.strip()
        self.artist = artist.strip()
        self.next = None
        self.prev = None


class MusicPlaylist:
    """Music playlist using a Circular Doubly Linked List."""

    def __init__(self):
        self.head = None
        self.current_song = None

    # -------------------------------------------------
    # ADD SONG
    # -------------------------------------------------
    def add_song(self, title, artist):
        title = title.strip()
        artist = artist.strip()

        if not title or not artist:
            print("\nError: Song title and artist cannot be blank!")
            return

        # Check duplicate song
        if self.head is not None:
            current = self.head

            while True:
                if (current.title.lower() == title.lower()
                        and current.artist.lower() == artist.lower()):
                    print("\nError: This song already exists!")
                    return

                current = current.next

                if current == self.head:
                    break

        new_song = SongNode(title, artist)

        # If playlist is empty
        if self.head is None:
            self.head = new_song

            new_song.next = new_song
            new_song.prev = new_song

            self.current_song = new_song

            print(f"\nSuccess: First Song '{title}' added!")
            return

        # Add at the end
        tail = self.head.prev

        new_song.prev = tail
        new_song.next = self.head

        tail.next = new_song
        self.head.prev = new_song

        print(f"\nSuccess: Song '{title}' added to playlist!")

    # -------------------------------------------------
    # REMOVE SONG
    # -------------------------------------------------
    def remove_song(self, title):
        if self.head is None:
            print("\nError: Playlist is already empty!")
            return

        title = title.strip()
        current = self.head

        # Search song
        while True:
            if current.title.lower() == title.lower():
                break

            current = current.next

            if current == self.head:
                print(
                    f"\nError: Song titled '{title}' "
                    "was not found in the playlist!"
                )
                return

        print(f"\nRemoving '{current.title}' from playlist...")

        # Only one song
        if current.next == current:
            self.head = None
            self.current_song = None

            print("The playlist is now completely empty.")
            return

        # If current song is being removed,
        # move to the next song
        if current == self.current_song:
            self.current_song = current.next

        # If head is being removed
        if current == self.head:
            self.head = current.next

        # Remove node
        current.prev.next = current.next
        current.next.prev = current.prev

        current.next = None
        current.prev = None

        print(f"Success: '{title}' has been successfully deleted!")

    # -------------------------------------------------
    # SHOW PLAYLIST
    # -------------------------------------------------
    def show_playlist(self):
        if self.head is None:
            print(
                "\nYour Playlist is empty! "
                "Please add some songs first."
            )
            return

        print("\n" + "=" * 55)
        print("                    YOUR PLAYLIST")
        print("=" * 55)

        current = self.head
        index = 1

        while True:
            if current == self.current_song:
                status = " <-- NOW PLAYING"
            else:
                status = ""

            print(
                f"{index}. {current.title} - "
                f"{current.artist}{status}"
            )

            current = current.next
            index += 1

            if current == self.head:
                break

        print("=" * 55)

    # -------------------------------------------------
    # PLAY NEXT SONG
    # -------------------------------------------------
    def play_next(self):
        if self.current_song is None:
            print("\nError: No songs available to play!")
            return

        self.current_song = self.current_song.next

        print(
            f"\nNow Playing: "
            f"{self.current_song.title} "
            f"[{self.current_song.artist}]"
        )

    # -------------------------------------------------
    # PLAY PREVIOUS SONG
    # -------------------------------------------------
    def play_prev(self):
        if self.current_song is None:
            print("\nError: No songs available to play!")
            return

        self.current_song = self.current_song.prev

        print(
            f"\nNow Playing: "
            f"{self.current_song.title} "
            f"[{self.current_song.artist}]"
        )


# =====================================================
# MENU
# =====================================================

def show_menu():
    print("\n" + "=" * 40)
    print("           MUSIC PLAYER MENU")
    print("=" * 40)
    print("1. Add New Song")
    print("2. Remove a Song")
    print("3. View Entire Playlist")
    print("4. Play Next Track")
    print("5. Play Previous Track")
    print("6. Exit Player")
    print("=" * 40)


# =====================================================
# MAIN PROGRAM
# =====================================================

def main():

    player = MusicPlaylist()

    # -------------------------------------------------
    # DEFAULT SONGS
    # -------------------------------------------------

    player.add_song("Tum Hi Ho", "Arijit Singh")
    player.add_song("Despacito", "Luis Fonsi")

    # -------------------------------------------------
    # MAIN LOOP
    # -------------------------------------------------

    while True:

        show_menu()

        choice = input(
            "Select an option (1-6): "
        ).strip()

        # -------------------------------------------------
        # OPTION 1 - ADD SONG
        # -------------------------------------------------

        if choice == "1":

            title = input(
                "Enter Song Title: "
            ).strip()

            artist = input(
                "Enter Artist Name: "
            ).strip()

            player.add_song(title, artist)

        # -------------------------------------------------
        # OPTION 2 - REMOVE SONG
        # -------------------------------------------------

        elif choice == "2":

            title = input(
                "Enter the exact title of the song to remove: "
            ).strip()

            if title:
                player.remove_song(title)
            else:
                print("\nError: Song title cannot be blank!")

        # -------------------------------------------------
        # OPTION 3 - SHOW PLAYLIST
        # -------------------------------------------------

        elif choice == "3":

            player.show_playlist()

        # -------------------------------------------------
        # OPTION 4 - NEXT SONG
        # -------------------------------------------------

        elif choice == "4":

            player.play_next()

        # -------------------------------------------------
        # OPTION 5 - PREVIOUS SONG
        # -------------------------------------------------

        elif choice == "5":

            player.play_prev()

        # -------------------------------------------------
        # OPTION 6 - EXIT
        # -------------------------------------------------

        elif choice == "6":

            print("\nShutting Down Music Player...")
            print("Thank you for using the Music Player!")

            break

        # -------------------------------------------------
        # INVALID OPTION
        # -------------------------------------------------

        else:

            print(
                "\nInvalid Choice!"
                " Please select a number from 1 to 6."
            )

        time.sleep(0.5)


# =====================================================
# PROGRAM START
# =====================================================

if __name__ == "__main__":
    main()