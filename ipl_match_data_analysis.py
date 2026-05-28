import pandas as pd

# =========================================
# Load IPL Match Dataset
# =========================================

matches_df = pd.read_csv(r"try\tasks\matches.csv")

print("\n========== IPL DATASET ==========\n")

print(matches_df.head())


# =========================================
# Dataset Overview
# =========================================

print("\nDataset Size :")
print(f"Rows : {matches_df.shape[0]}")
print(f"Columns : {matches_df.shape[1]}")

print("\nAvailable Columns:\n")

for col in matches_df.columns:
    print(col)


# =========================================
# Total Matches Per Season
# =========================================

season_wise_matches = (
    matches_df["season"]
    .value_counts()
    .sort_index()
)

print("\nMatches Played Every Season:\n")
print(season_wise_matches)


# =========================================
# Teams With Highest Victories
# =========================================

winning_teams = (
    matches_df["winner"]
    .value_counts()
)

print("\nTop 5 Winning Teams:\n")
print(winning_teams.head())


best_team = winning_teams.idxmax()

print(f"\nMost Dominant Team : {best_team}")


# =========================================
# Stadium Analysis
# =========================================

eden_matches = matches_df[
    matches_df["venue"] == "Eden Gardens"
]

print("\nMatches Played at Eden Gardens :")
print(len(eden_matches))


# =========================================
# Player Of Match Awards
# =========================================

best_players = (
    matches_df["player_of_match"]
    .value_counts()
    .head(5)
)

print("\nTop Players Based On Awards:\n")
print(best_players)


# =========================================
# Missing Value Information
# =========================================

print("\nMissing Values In Dataset:\n")
print(matches_df.isnull().sum())


# =========================================
# Remove Missing Records
# =========================================

updated_df = matches_df.dropna()

print("\nDataset Shape After Cleaning :")
print(updated_df.shape)


# =========================================
# Sort Dataset By Season
# =========================================

season_sorted = matches_df.sort_values(
    by="season"
)

print("\nSorted Dataset Preview:\n")
print(season_sorted.head())


# =========================================
# Total Wins Team Wise
# =========================================

team_total_wins = (
    matches_df.groupby("winner")
    .size()
    .sort_values(ascending=False)
)

print("\nOverall Team Wins:\n")
print(team_total_wins)


# =========================================
# Toss Decision Statistics
# =========================================

choose_bat = matches_df[
    matches_df["toss_decision"] == "bat"
]

choose_field = matches_df[
    matches_df["toss_decision"] == "field"
]


bat_win_percentage = (
    (
        choose_bat["toss_winner"]
        ==
        choose_bat["winner"]
    ).mean()
) * 100


field_win_percentage = (
    (
        choose_field["toss_winner"]
        ==
        choose_field["winner"]
    ).mean()
) * 100


print("\nToss Decision Winning Percentage:\n")

print(
    f"Batting First Success Rate  : "
    f"{bat_win_percentage:.2f}%"
)

print(
    f"Fielding First Success Rate : "
    f"{field_win_percentage:.2f}%"
)


# =========================================
# Venue With Maximum Matches
# =========================================

popular_venues = (
    matches_df["venue"]
    .value_counts()
)

print("\nTop Match Venues:\n")
print(popular_venues.head())


# =========================================
# Final Message
# =========================================

print("\nIPL Match Analysis Completed Successfully 🏏🚀")