from utils.deck import create_deck, shuffle, compare_cards

def create_player(name :str = "AI") -> dict:
    player = {}
    player["name"] = name
    player["hend"] = []
    player["won_pile"] = []
    return player


def init_game()->dict:
    p1 = create_player()
    p2 = create_player("Pini")
    deck = create_deck()
    shuffle(deck)
    p1["hend"] = deck[:26]
    p2["hend"] = deck[25:53]
    game_dict = {"deck": deck, "player_1": p1, "player_2": p2}
    return game_dict


def play_round(p1:dict,p2:dict):
    p1_hend = p1["hend"].pop()
    p2_hend = p2["hend"].pop()   
    if compare_cards(p1_hend, p2_hend)=="p1":
        p1["won_pile"].append(p1_hend)
        p1["won_pile"].append(p2_hend)
    elif compare_cards(p1_hend, p2_hend)=="p2":
        p1["won_pile"].append(p1_hend)
        p1["won_pile"].append(p2_hend)
        
