<div align="center">

🎵 Music Playlist Management System

A Circular Doubly Linked List Based Music Player in Python

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Data%20Structure-Circular%20Doubly%20Linked%20List-orange" alt="Data Structure">
  <img src="https://img.shields.io/badge/Status-Completed-success" alt="Status">
  <img src="https://img.shields.io/badge/Project-Academic-purple" alt="Academic Project">
</p>

<p>
  A console-based music playlist application built to demonstrate how a
  <strong>Circular Doubly Linked List</strong> can be used to manage songs
  and navigate forward and backward through a playlist.
</p>

</div>

📌 About The Project

Music Playlist Management System is a Python-based console application that
implements a playlist using a Circular Doubly Linked List.

Each song is stored as a node containing:

🎵 Song title

🎤 Artist name

➡️ Pointer to the next song

⬅️ Pointer to the previous song

Because the list is circular, the player can continuously move from the last
song back to the first song and from the first song back to the last song.

This project was developed as a practical implementation of Data Structures
and Algorithms (DSA) using Python.

✨ Features

Feature

Description

➕ Add Song

Add a new song with title and artist

🗑️ Remove Song

Remove a song by title

📋 View Playlist

Display all songs and the current song

⏭️ Play Next

Move to the next song

⏮️ Play Previous

Move to the previous song

🔁 Circular Navigation

Automatically loops through the playlist

🚫 Duplicate Protection

Prevents duplicate title + artist combinations

⚠️ Error Handling

Handles empty playlists and invalid input

🧠 Data Structure

The project uses a Circular Doubly Linked List.

Structure

                 ┌──────────────────────────────┐
                 │                              │
                 ▼                              │
        ┌──────────────┐      ┌──────────────┐  │
        │   Song 1     │ ⇄    │   Song 2     │  │
        │              │      │              │  │
        │ next ────────┼─────►│ next ────────┼──┤
        │ prev ◄───────┼──────┤ prev ◄───────┼──┘
        └──────────────┘      └──────────────┘
                 ▲
                 │
                 └────────────── Song 3 ...

Why Circular Doubly Linked List?

A normal linked list has a clear beginning and end. A music playlist,
however, can naturally loop:

Song A → Song B → Song C
  ↑                 ↓
  └─────────────────┘

The prev pointer also allows backward navigation:

Song A ⇄ Song B ⇄ Song C

This makes the data structure suitable for Next Track and
Previous Track operations.

🏗️ Project Structure

Music-Playlist-Management-System/
│
├── song.py          # Main Python application
├── README.md        # Project documentation
└── .gitignore       # Files ignored by Git

⚙️ Requirements

Python 3.10 or newer

VS Code or any Python-compatible IDE

No external Python packages are required

🚀 How To Run

1. Clone the repository

git clone https://github.com/YOUR-USERNAME/music-playlist-management-system.git

2. Open the project

cd music-playlist-management-system

3. Run the program

python song.py

On some systems you may need:

python3 song.py

🎮 Menu

When the program starts, you will see:

========================================
           MUSIC PLAYER MENU
========================================
1. Add New Song
2. Remove a Song
3. View Entire Playlist
4. Play Next Track
5. Play Previous Track
6. Exit Player
========================================

Example

Success: First Song 'Tum Hi Ho' added!
Success: Song 'Despacito' added to playlist!

1. Add New Song
2. Remove a Song
3. View Entire Playlist
4. Play Next Track
5. Play Previous Track
6. Exit Player

🔄 How The Playlist Works

Add Song

A new SongNode is created and inserted at the end of the circular list.

Before:

A ⇄ B ⇄ C
↑       ↓
└───────┘

After adding D:

A ⇄ B ⇄ C ⇄ D
↑             ↓
└─────────────┘

Play Next

self.current_song = self.current_song.next

Play Previous

self.current_song = self.current_song.prev

Remove Song

The node is disconnected by updating both neighboring nodes:

current.prev.next = current.next
current.next.prev = current.prev

⏱️ Complexity

Let n be the number of songs.

Operation

Time Complexity

Add Song

O(n)

Remove Song

O(n)

View Playlist

O(n)

Play Next

O(1)

Play Previous

O(1)

Search Song

O(n)

Note: Adding is O(n) in this implementation because duplicate checking
scans the playlist. The actual insertion at the tail is O(1).

🎯 Learning Objectives

This project demonstrates:

Classes and objects in Python

Node-based data structures

Circular linked lists

Doubly linked lists

Pointers/references

Insertion and deletion

Traversal

Searching

Menu-driven programming

Input validation

Time complexity analysis

🛠️ Technologies Used

Python

Circular Doubly Linked List

Object-Oriented Programming

VS Code

Git & GitHub

🔮 Future Improvements

Possible upgrades for a more advanced version:

Search songs by title or artist

Pause and resume functionality

Shuffle playlist

Save playlist to a file

Load playlist when the application starts

Song duration

Playlist creation and deletion

Graphical User Interface

Audio playback using a Python library

Database integration

👨‍💻 Author

Sumit Kumar

A Data Structures & Algorithms project demonstrating the practical use of
a Circular Doubly Linked List.

⭐ Support

If you found this project useful for learning Data Structures and Algorithms,
consider giving the repository a ⭐.

<div align="center">

🎵 Built with Python • Powered by Data Structures • Made for Learning

</div>