import sqlite3
#kõik mängud
def get_all_games():
   with sqlite3.connect("TopGamesDB (1).db") as conn:
      cursor = conn.cursor()

      cursor.execute("""
        select id, name, releaseyear
        from game
        order by releaseyear;""")
      return cursor.fetchall()
def get_games_with_genres():
   with sqlite3.connect("TopGamesDB (1).db") as conn:
      cursor = conn.cursor()

      cursor.execute("""
        SELECT Game.name, Genre.name
        FROM Game
        JOIN GenreInGame ON Game.id = GenreInGame.gameId
        JOIN Genre ON Genre.id = GenreInGame.genreId
        ORDER BY Game.name, Genre.name;""")
      return cursor.fetchall()

def search_games(keyword):
    with sqlite3.connect("TopGamesDB (1).db") as conn:
        cursor = conn.cursor()

        keyword_lower = keyword.lower()
        cursor.execute("""
            SELECT id, name, releaseyear
            FROM game
            WHERE LOWER (name) LIKE ?
            ORDER BY name;
            """, (f"%{keyword_lower}%",))
        return cursor.fetchall()

games = search_games ("zel")
for game in games:
    print(f"Game: {game[0]}:  {game[1]}")
print(games)