import sqlite3

def get_games_by_genre(genre_name):
    with sqlite3.connect("TopGamesDB (1).db") as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT Game.name, Game.releaseYear, Genre.name
            FROM Game
            JOIN GenreInGame ON Game.id = GenreInGame.gameId
            JOIN Genre ON Genre.id = GenreInGame.genreId
            WHERE LOWER(Genre.name) = LOWER(?)
            ORDER BY Game.name;
        """, (genre_name,))
        return cursor.fetchall()
games = get_games_by_genre("Action")
for game in games:
    print(f"Game: {game[0]} ({game[1]}), Genre: {game[2]}")
print(games)