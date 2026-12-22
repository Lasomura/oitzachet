def guess_game(secret, attempt):
    if attempt > secret:
        return "меньше"
    elif attempt < secret:
        return "больше"
    else:
        return "угадал"


print(guess_game(10, 15))  
print(guess_game(10, 5))   
print(guess_game(10, 10))  
