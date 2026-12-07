from adafruit_circuitplayground.express import cpx
import random

p_points = 0
while True:
    p_score = 0
    d_score = 0
    player_stay = False
    while True:
        if cpx.button_a:
            p_draw = random.randint(1,10)
            p_score = p_score + p_draw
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
            d_draw = random.randint(1,10)
            d_score = d_score + d_draw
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
