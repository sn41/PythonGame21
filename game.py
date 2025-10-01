import random

class Deck:
    suit = ["крести", "треф", "буби", "пики"]
    card = ["шесть", "семь", "восемь", "девять", "десять", "король", "дама", "валет", "туз"]
    points = [6, 7, 8, 9, 10, 4, 3, 2, 1]

    def __init__(self):
        self.exists = [True] * 36

    @staticmethod
    def get_point_name(point):
        if point == 1:
            return "очко"
        elif 1 < point < 5:
            return "очка"
        else:
            return "очков"

    def get_name(self, id):
        point = self.get_point(id)
        index_card = id % 9
        card_name = self.card[index_card]
        point_name = self.get_point_name(point)
        index_suit = id // 9
        suit = self.suit[index_suit]
        return f"{point} {point_name}, {card_name}, {suit}"

    def get_id(self):
        while True:
            i = random.randint(0, 35)
            if self.exists[i]:
                self.exists[i] = False
                return i

    def get_point(self, id):
        return self.points[id % 9]


def fun(deck, total):
    id = deck.get_id()
    total += deck.get_point(id)
    name = deck.get_name(id)
    print(f"{total}\t{name}")

    if total > 21:
        print("Вы проиграли!!")
    elif total == 21:
        print("Вы выиграли!!")
    else:
        s = input("Ещё? У - да, N - нет: ").strip().lower()
        if s and s[0] == 'y':
            fun(deck, total)


def main():
    deck = Deck()
    total = 0
    while True:
        id = deck.get_id()
        total += deck.get_point(id)
        name = deck.get_name(id)
        print(f"{total}\t{name}")

        fun(deck, total)

        s = input("Играем? У - да, N - нет: ").strip().lower()
        if not (s and s[0] == 'y'):
            break


if __name__ == "__main__":
    main()
