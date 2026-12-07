from adafruit_circuitplayground.express import cpx
import random

p_points = 0
while True:
    p_score = 0
    d_score = 0

    p_value = 0
    d_value = 0

    p_aces = 0
    d_aces= 0
    player_stay = False
    game_over = False
    deck = ["A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K"] * 4
    while True:
        if cpx.button_a:
            try:
                p_draw = random.choice(deck)
                deck.remove(p_draw)
            except IndexError:
                print("The card deck is empty")
                game_over = True
                break
            if p_draw == "A":
                if p_score + 11 <= 21:
                    p_value = 11
                    p_aces = p_aces + 1
                else:
                    p_value = 1
            elif p_draw == "J" or p_draw == "Q" or p_draw == "K":
                p_value = 10
            else:
                p_value = int(p_draw)
            p_score = p_score + p_value
            while p_score > 21 and p_aces > 0:
                p_aces = p_aces - 1
                p_score = p_score - 10
            print(f"Player drew: {p_draw}\nPlayer total: {p_score}")
            if p_score == 21:
                p_points = p_points + 2
                result = "Win"
                player_stay = False
                break
            elif p_score > 21:
                result = "Lose, Player bust"
                player_stay = False
                break
        elif cpx.button_b:
            player_stay = True
            break
    if player_stay:
        while d_score < 17:
            try:
                d_draw = random.choice(deck)
                deck.remove(d_draw)
            except IndexError:
                print("The card deck is empty")
                game_over = True
                break
            if d_draw == "A":
                if d_score + 11 <= 21:
                    d_value = 11
                    d_aces = d_aces + 1
                else:
                    d_value = 1
            elif d_draw == "J" or d_draw == "Q" or d_draw == "K":
                d_value = 10
            else:
                d_value = int(d_draw)
            d_score = d_score + d_value
            while d_score > 21 and d_aces > 0:
                d_aces = d_aces - 1
                d_score = d_score - 10
            print(f"Dealer drew: {d_draw}\nDealer total: {d_score}")
        if not game_over:
            if d_score == 21:
                result = "Lose"
            elif d_score > 21:
                p_points = p_points + 1
                result = "Win, Dealer bust"
            elif d_score > p_score:
                result = "Lose"
            elif d_score < p_score:
                p_points = p_points + 1
                result = "Win"
            else:
                result = "Tie"
            print(f"Player Score: {p_score}\nDealer Score: {d_score}")
            print(f"Result: {result}\nPlayer Points: {p_points}")
    if game_over:
        break


