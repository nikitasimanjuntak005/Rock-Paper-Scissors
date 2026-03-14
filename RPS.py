import random

def player(prev_play, opponent_history=[]):

    if prev_play != "":
        opponent_history.append(prev_play)

    # langkah pertama
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # counter move
    counter = {"R": "P", "P": "S", "S": "R"}

    # simpan pola
    patterns = {}

    for i in range(len(opponent_history) - 4):
        pattern = "".join(opponent_history[i:i+4])
        next_move = opponent_history[i+4]

        if pattern not in patterns:
            patterns[pattern] = []

        patterns[pattern].append(next_move)

    last_pattern = "".join(opponent_history[-4:])

    if last_pattern in patterns:
        prediction = max(set(patterns[last_pattern]), key=patterns[last_pattern].count)
    else:
        prediction = random.choice(["R", "P", "S"])

    return counter[prediction]