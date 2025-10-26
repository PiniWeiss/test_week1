from game_logic.game import play_round, init_game

def main():
    game = init_game()
    while len(game["player_1"]["hend"]) > 0:
        play_round(game["player_1"],game["player_2"])
    if len(game["player_1"]["won_pile"]) > len(game["player_2"]["won_pile"]):
        print(f"{game["player_1"]["name"]} is the winner!")
    elif len(game["player_2"]["won_pile"]) > len(game["player_1"]["won_pile"]):
        print(f"{game["player_2"]["name"]} is the winner!")
    elif len(game["player_1"]["won_pile"]) == len(game["player_2"]["won_pile"]):
        print("there are no winners.")

main()