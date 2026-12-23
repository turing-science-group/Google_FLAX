# 10 vertices (main characters)
vertices = [ "Napoleon", "Snowball",
    "Squealer", "Old Major",
    "Boxer", "Benjamin",
    "Clover", "Moses",
    "Mollie", "Mr. Jones" ]

# Complete directed edge list: (winner, loser) for all 45 unique pairs
directed_edges = [ # Napoleon (9 wins)
    ("Napoleon", "Snowball"),
    ("Napoleon", "Squealer"),
    ("Napoleon", "Old Major"),
    ("Napoleon", "Boxer"),
    ("Napoleon", "Benjamin"),
    ("Napoleon", "Clover"),
    ("Napoleon", "Moses"),
    ("Napoleon", "Mollie"),
    ("Napoleon", "Mr. Jones"),
    # Snowball (8 wins)
    ("Snowball", "Squealer"),
    ("Snowball", "Old Major"),
    ("Snowball", "Boxer"),
    ("Snowball", "Benjamin"),
    ("Snowball", "Clover"),
    ("Snowball", "Moses"),
    ("Snowball", "Mollie"),
    ("Snowball", "Mr. Jones"),
    # Squealer (7 wins)
    ("Squealer", "Old Major"),
    ("Squealer", "Boxer"),
    ("Squealer", "Benjamin"),
    ("Squealer", "Clover"),
    ("Squealer", "Moses"),
    ("Squealer", "Mollie"),
    ("Squealer", "Mr. Jones"),
    # Old Major (6 wins)
    ("Old Major", "Boxer"),
    ("Old Major", "Benjamin"),
    ("Old Major", "Clover"),
    ("Old Major", "Moses"),
    ("Old Major", "Mollie"),
    ("Old Major", "Mr. Jones"),
    # Boxer (5 wins)
    ("Boxer", "Benjamin"),
    ("Boxer", "Clover"),
    ("Boxer", "Moses"),
    ("Boxer", "Mollie"),
    ("Boxer", "Mr. Jones"),
    # Benjamin (4 wins)
    ("Benjamin", "Clover"),
    ("Benjamin", "Moses"),
    ("Benjamin", "Mollie"),
    ("Benjamin", "Mr. Jones"),
    # Clover (3 wins)
    ("Clover", "Moses"),
    ("Clover", "Mollie"),
    ("Clover", "Mr. Jones"),
    # Moses (2 wins)
    ("Moses", "Mollie"),
    ("Moses", "Mr. Jones"),
    # Mollie (1 win)
    ("Mollie", "Mr. Jones"), ]

print( len(directed_edges) == len(vertices) * (len(vertices) - 1) // 2 == 45 ) # Verify completeness: 45 unique unordered pairs covered


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def get_prime_cards(n):
    # Generates a list of true primes up to N
    cards = []
    for i in range(2, n + 1):
        if is_prime(i):
            cards.append(i)
    return cards

def play_game():
    print("Welcome to the Prime Integer Game!\n")
    while True:
        try:
            n = int(input("Please enter the upper bound N for the prime-numbered cards. "))
            if n < 2:
                print("Please enter a number greater than or equal to 2 to have valid prime cards.")
                continue
            break
        except ValueError:
            print("That is an invalid input. Please enter a valid integer.")

    # Initialize hands and game state
    player1_hand = get_prime_cards(n)
    player2_hand = list(player1_hand)  # Clone hand for Player 2

    player1_score = 0
    player2_score = 0

    running_sum = 0
    current_turn = 1

    print(f"\nThe players start with these cards. {player1_hand}.")

    while len(player1_hand) > 0 or len(player2_hand) > 0:
        print(f"\nThe current running sum of played cards is {running_sum}.")
        print(f"The score is Player 1 with {player1_score} points and Player 2 with {player2_score} points.")

        # Determine whose turn it is
        if current_turn == 1:
            active_player = "Player 1"
            active_hand = player1_hand
        else:
            active_player = "Player 2"
            active_hand = player2_hand

        if len(active_hand) == 0:
            print(f"{active_player} has no cards left, so their turn will be passed.")
            current_turn = 3 - current_turn  # Swap turn
            continue

        print(f"It is now {active_player}'s turn. Your current hand contains the cards {active_hand}.")

        # Prompt card selection
        while True:
            try:
                card = int(input(f"{active_player}, please choose a card to play from your hand. "))
                if card in active_hand:
                    active_hand.remove(card)
                    break
                else:
                    print(f"That is an invalid card. Please choose a card that is actually in your hand. Your hand contains {active_hand}.")
            except ValueError:
                print("Please enter a valid card value as an integer.")

        running_sum += card
        print(f"{active_player} played the card {card}. The new running sum is {running_sum}.")

        # Check if the sum is prime
        if is_prime(running_sum):
            print(f"The running sum {running_sum} is a prime number.")
            while True:
                choice = input(f"{active_player}, do you want to take this trick and collect {running_sum} points? Please enter yes or no. ").strip().lower()
                if choice in ['y', 'yes', 'y.']:
                    if current_turn == 1:
                        player1_score += running_sum
                    else:
                        player2_score += running_sum
                    running_sum = 0
                    print(f"{active_player} successfully took the trick.")
                    break
                elif choice in ['n', 'no', 'n.']:
                    print(f"{active_player} chose to pass and let the game continue.")
                    break
                else:
                    print("Please enter either yes or no.")

        # Swap turn
        current_turn = 3 - current_turn

    print("\nThe game is now over!")
    print(f"The final scores are Player 1 with {player1_score} points and Player 2 with {player2_score} points.")
    if player1_score > player2_score:
        print("Player 1 wins the game.")
    elif player2_score > player1_score:
        print("Player 2 wins the game.")
    else:
        print("The game ended in a tie.")

# Run the game
play_game()
