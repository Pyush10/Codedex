liked_songs = {
    'Bad Habits' : 'Ed Sheera',
    'I\'m Just Ken' : 'Ryan Gosling',
    'Mastermind' : 'Taylor Swift',
    'Uptown Funk' : 'Mark Ronson ft. Bruno Mars',
    'Ghost' :'Justin Bieber'
}

with open('liked_songs.txt','w') as f:
    f.write("Liked Songs:\n")
    for title,artist in liked_songs.items():
        f.write(f"{title} by {artist}\n")
