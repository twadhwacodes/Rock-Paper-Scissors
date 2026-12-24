import random

print("Rock-Paper-Scissors")
print("-" * 75)
print("Instructions:-")
print("* Rock wins over Scissors")
print("* Scissors wins over Paper")
print("* Paper wins over Rock")
print("." * 75)

VALID_MOVES = {"rock", "paper", "scissors"}
ALIASES = {"r": "rock", "p": "paper", "s": "scissors", "scissor": "scissors"}
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

while True:
    try:
        rounds = int(input("Number of rounds to compete:- "))
        if rounds > 0:
            break
        print("Enter a number greater than 0.")
    except ValueError:
        print("Please enter a valid integer.")

bet_choice = input("Wanna place a bet? (yes/no):- ").strip().lower()
placing_bet = bet_choice in {"yes", "y", "yeah"}

bet_1 = bet_2 = bet_all = 0
if placing_bet:
    while True:
        try:
            bet_1 = int(input("Player bet amount:- $"))
            if bet_1 > 0:
                break
            print("Bet must be greater than 0.")
        except ValueError:
            print("Please enter a valid integer.")
    bet_2 = random.randint(100, 10000)
    bet_all = bet_1 + bet_2
    print(f"Player placed ${bet_1} | Computer placed ${bet_2}")

print("." * 75)
print("Start")

p_count = 0
c_count = 0

for i in range(1, rounds + 1):
    while True:
        raw = input(f"Round {i} - Shoot (rock/paper/scissors):- ").strip().lower()
        user = ALIASES.get(raw, raw)
        if user in VALID_MOVES:
            break
        print("Invalid move. Type rock, paper, or scissors (or r/p/s).")

    comp = random.choice(["rock", "paper", "scissors"])
    print("Computer Shoot:-", comp)

    if user == comp:
        print("It's a Tie")
    elif BEATS[user] == comp:
        print("Player wins the round")
        p_count += 1
    else:
        print("Computer wins the round")
        c_count += 1

    print(f"Score -> Player: {p_count} | Computer: {c_count}")
    print("." * 75)

print("-" * 75)
if p_count > c_count:
    print("You won!")
    if placing_bet:
        print(f"Here's your winning amount:- ${bet_all}")
elif c_count > p_count:
    print("You lost!")
else:
    print("It's a tie!")
    if placing_bet:
        print(f"Here's your bet back:- ${bet_1}")
print("-" * 75)
