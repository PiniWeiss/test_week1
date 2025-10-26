import random 

CARDS_RANK = {"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":11,"Q":12,"K":13,"A":14}
CARDS_SUITE = ["H", "D", "S", "C"]


def create_card(rank:str, suite:str)->dict:
    global CARDS_RANK
    card_dict = {}
    card_dict["rank"] = rank
    card_dict["suite"] = suite
    card_dict["value"] = CARDS_RANK[rank]
    return card_dict


def create_deck()-> list[dict]:
    global CARDS_RANK
    global CARDS_SUITE
    deck_list = []
    for r in CARDS_RANK:
        for s in CARDS_SUITE:
            deck_list.append(create_card(r,s))
    return deck_list


def shuffle(deck: list[dict]) -> list[dict]:
    for i in range(999):
        index1 = random.randint(0,51)
        index2 = random.randint(0,51)
        if index1 == index2:
            continue
        else:
            deck[index1], deck[index2] = deck[index2], deck[index1]
        
    return deck


def compare_cards(p1_card: dict, p2_card: dict) -> str:
    if p1_card["value"] == p2_card["value"]:
        return 'WAR'
    elif p1_card["value"] > p2_card["value"]:
        return 'p1'
    elif p2_card["value"] > p1_card["value"]:
        return "p2"
    

    