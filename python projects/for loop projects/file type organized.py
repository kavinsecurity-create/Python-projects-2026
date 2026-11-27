files = [
    "photo.jpg",
    "report.pdf",
    "music.mp3",
    "virus.exe",
    "notes.txt",
    "setup.exe"
]

for file in files:
    if file.endswith(".exe"):
        print(f"Potential Executable : {file}")