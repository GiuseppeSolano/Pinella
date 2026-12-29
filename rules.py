def is_tris(cards):
    rank = cards[0]["rank"]
    suits = [cards[0]["suit"]]
    tris = True
    for card in cards[1:]:
        if (card["rank"]!=rank): 
            tris = False
            break
        if card["suit"] in suits:
            tris = False
            break
        suits.append(card["suit"])
    if tris:
        return True
    return False
