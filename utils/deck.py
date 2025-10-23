import random as r

def create_card(rank:str,suite:str) -> dict:#חייב לחזור לזה
    card_dict ={}
    d_rank = {"2":2, "3": 3, "4":4, "5":5, "6":6, "7":7, "8":8,"9":9,"10":10,"J":11,"Q":11,"K":12,"A":13}
    if suite == "H":
        card_dict["suite"] = suite
        card_dict['rank'] = rank
        card_dict['value'] = d_rank[rank]
    elif suite == "C":
        card_dict["suite"] = suite
        card_dict['rank'] = rank
        card_dict['value'] = d_rank[rank]
    elif suite == "D":
        card_dict["suite"] = suite
        card_dict['rank'] = rank
        card_dict['value'] = d_rank[rank]
    elif suite == "S":
        card_dict["suite"] = suite
        card_dict['rank'] = rank
        card_dict['value'] = d_rank[rank]
    return card_dict



def compare_cards(p1_card:dict, p2_card:dict) -> str:
    if p1_card["value"] == p2_card["value"]:
        return "war"
    elif p1_card["value"] > p2_card["value"]:
        return "p1"
    elif p2_card['value'] > p2_card["value"]:
        return "p2"
    


def create_deck() -> list[dict]:# חייב לחזור לזה אחרי יצירת קלף
    deck = []
    names_of_rank = ["1","2","3","4","5","6","7","8","9","10","J","Q","K","A"]
    for i in names_of_rank:
        deck.append(create_card(i, "H"))
    for i in range(1,14):
        deck.append(create_card(i, "S"))
    for i in range(1,14):
        deck.append(create_card(i, "C"))
    for i in range(1,14):
        deck.append(create_card(i, "D"))
    return deck

print(create_deck())

def shuffle(deck:list[dict]) -> list[dict]:
    deck = []
    for i in range(100):
        deck[r.randint(0,52)] = deck[r.randint(0,52)]
    return deck
    


