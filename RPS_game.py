import random

def play(player1, player2, num_games, verbose=False):
    p1_prev_play = ""
    p2_prev_play = ""
    results = {"p1": 0, "p2": 0, "tie": 0}

    for _ in range(num_games):
        p1_play = player1(p2_prev_play)
        p2_play = player2(p1_prev_play)

        if p1_play == p2_play:
            results["tie"] += 1
            winner = "Tie"
        elif (p1_play == "P" and p2_play == "R") or \
             (p1_play == "R" and p2_play == "S") or \
             (p1_play == "S" and p2_play == "P"):
            results["p1"] += 1
            winner = "Player 1"
        else:
            results["p2"] += 1
            winner = "Player 2"

        if verbose:
            print("Player 1:", p1_play, "| Player 2:", p2_play, "|", winner)

        p1_prev_play = p1_play
        p2_prev_play = p2_play

    games_played = results["p1"] + results["p2"]

    if games_played > 0:
        win_rate = results["p1"] / games_played * 100
    else:
        win_rate = 0

    print("Final results:", results)
    print("Player 1 win rate:", win_rate)
    return win_rate


def quincy(prev_play, counter=[0]):
    moves = ["R", "R", "P", "P", "S"]
    counter[0] += 1
    return moves[counter[0] % len(moves)]


def abbey(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) < 2:
        return "R"

    last_move = opponent_history[-1]
    counter = {"R": "P", "P": "S", "S": "R"}

    return counter[last_move]


def kris(prev_play):
    return "P"


def mrugesh(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) < 10:
        return "R"

    most_common = max(set(opponent_history), key=opponent_history.count)
    counter = {"R": "P", "P": "S", "S": "R"}

    return counter[most_common]