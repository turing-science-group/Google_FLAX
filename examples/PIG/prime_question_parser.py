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

import random
import re
import nltk

pig_grammar = nltk.CFG.fromstring("""
    S -> SetupQ '?' | MechanicsQ '?' | MoveQ '?' | ConflictQ '?' | OwnershipQ '?' | SimultaneousQ '?'

    SetupQ -> 'What' 'is' 'on' 'each' 'card' ',' 'and' 'how' 'are' 'they' 'set' 'up' StartTime OptGraph

    MechanicsQ -> 'How' 'do' 'players' 'take' 'turns' 'in' GameName
    MechanicsQ -> 'How' 'is' 'the' 'winner' 'decided' EndTime

    MoveQ -> 'Can' 'a' 'player' MoveVerbInf Card 'to' AnyVertex OptGraph

    ConflictQ -> MoveClauseA 'onto' ConflictVertex 'at' 'the' 'same' 'time' MoveClauseB 'there' '.' 'What' 'happens'
    ConflictQ -> 'What' 'happens' 'if' PossCardA 'and' PossCardB CollideVerb 'on' ConflictVertex

    OwnershipQ -> 'If' MoveClauseA 'off' NamedVertex 'onto' AdjVertex ',' 'does' PlayerA 'lose' 'ownership' 'of' NamedVertex
    OwnershipQ -> 'If' Card 'and' 'an' 'opposing' Card CollideVerb 'on' ConflictVertex 'and' 'both' 'are' 'eliminated' ',' 'who' 'owns' 'that' 'vertex'

    SimultaneousQ -> MoveClauseA 'onto' 'a' 'vertex' 'occupied' 'by' PossCardB ',' 'while' PlayerB MoveVerbFin Card 'away' 'on' 'the' 'same' 'turn' '.' 'Is' Card 'eliminated'

    MoveClauseA -> PlayerA MoveVerbFin Card
    MoveClauseB -> PlayerB MoveVerbFin Card

    PossCardA -> PossPlayerA Card
    PossCardB -> PossPlayerB Card

    Card  -> Char '(' Prime ')'
    Char  -> 'Benjamin' | 'Boxer' | 'Squealer' | 'Napoleon' | 'Snowball' | 'Clover' | 'Old' 'Major' | 'Mollie' | 'Moses' | 'Muriel'
    Prime -> '3' | '5' | '7' | '11' | '13' | '17' | '19'

    PlayerA     -> 'Player' 'A'
    PlayerB     -> 'Player' 'B'
    PossPlayerA -> 'Player' "A's"
    PossPlayerB -> 'Player' "B's"

    NamedVertex    -> 'vertex' VertexID
    AnyVertex      -> 'any' 'empty' 'vertex' | 'an' 'adjacent' 'vertex' | NamedVertex
    ConflictVertex -> 'a' 'vertex' | 'a' 'neutral' 'vertex' | 'the' 'same' 'vertex' | NamedVertex
    AdjVertex      -> 'an' 'adjacent' 'vertex' | NamedVertex
    VertexID       -> 'v1' | 'v2' | 'v3' | 'v4'

    GameName    -> 'PIG' | 'the' 'Prime' 'Integer' 'Game'
    OptGraph    -> 'on' 'the' 'graph' |
    MoveVerbInf -> 'move' | 'shift' | 'send'
    MoveVerbFin -> 'moves' | 'shifts' | 'sends'
    CollideVerb -> 'meet' | 'collide' | 'land' 'together'
    StartTime   -> 'initially' | 'at' 'the' 'start' 'of' 'the' 'game'
    EndTime     -> 'when' 'the' 'game' 'ends' | 'at' 'the' 'end' 'of' GameName
""")

def sample(grammar, symbol=None):
    if symbol is None:
        symbol = grammar.start()
    if isinstance(symbol, str):
        return [symbol]
    prod = random.choice(grammar.productions(lhs=symbol))
    out = []
    for sym in prod.rhs():
        out.extend(sample(grammar, sym))
    return out

def format_q(tokens):
    text = " ".join(tokens)
    text = re.sub(r"\s+([,.:!?\)])", r"\1", text)
    text = re.sub(r"\(\s+", "(", text)
    return text

random.seed(7)
for i in range(1, 31):
    print(f"{i:2d}. {format_q(sample(pig_grammar))}")
