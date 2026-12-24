class Player:
    def __init__(self, number, name):
        self.number = number
        self.name = name
        self.hand = []

    def get_num_cards(self):
        return len(self.hand)

    def get_hand(self):
        return [(card.to_dict() | {"sel": sel}) for card, sel in self.hand]

    def get_selected_cards(self):
        return [(card.to_dict() | {"sel": sel, "index":i}) for i,(card, sel) in enumerate(self.hand) if sel]
        
    def select_card(self, index):
        self.hand[index][1] = not self.hand[index][1]

    def __str__(self):
        tmp = ""
        for c in self.hand:
            tmp = tmp + c.__str__() + "\n"
        return tmp
