import pandas as pd
import sqlite3


database = 'database.sqlite'
conn = sqlite3.connect(database)

tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
print(tables)

csk_matches_2015 = pd.read_sql("""SELECT Match_Id, Team_2 AS Away_Team, Toss_Winner
Match_Winner
                                          FROM Match
                                          WHERE Team_1 =
                                          (SELECT Team_1
                                          FROM Match
                                          WHERE Team_1 == 3 AND Season_Id == 8)""", conn)
print("Matches PLayed by CSK in year 2015")

print(csk_matches_2015)

csk_wins = pd.read_sql("""SELECT *
                          FROM Match
                          WHERE Match_Winner == 3 AND Season_Id == 8""", conn)
print("\n Matches won by CSK as Home Team in year 2015 (Query from first image)")
print(csk_wins)

match_runs = pd.read_sql("""SELECT Match_Id, Runs_Scored AS Total_Runs, Innings_No
                           FROM Batsman_Scored
                           WHERE Total_Runs > 5 AND Match_Id IN
                           (SELECT Match_Id
                            FROM Match
                            WHERE Season_Id == 8)""", conn)

print("\n Batsman runs greater than 5 in matches played in 2015(Query from first image)")
print(match_runs)

avg_runs = pd.read_sql("""SELECT Match_Id, Runs_Scored AS Total_Runs, Innings_No
                          FROM Batsman_Scored
                          WHERE Innings_No == 1 AND Runs_Scored > 
                          (SELECT AVG(Runs_Scored)
                           FROM Batsman_Scored)""", conn)

print("\n Batsman runs greater than average runs scored (Query from first image)")
print(avg_runs)

