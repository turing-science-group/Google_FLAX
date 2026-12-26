import random
import re
import nltk

pig_grammar_english = nltk.CFG.fromstring(""" S -> SetupQ '?' | MechanicsQ '?' | MoveQ '?' | ConflictQ '?' | OwnershipQ '?' | SimultaneousQ '?'
    SetupQ -> 'What' 'is' 'on' 'each' 'card' ',' 'and' 'how' 'are' 'they' 'set' 'up' StartTime OptGraph
    MechanicsQ -> 'How' 'do' 'players' 'take' 'turns' 'in' GameName
    MechanicsQ -> 'How' 'is' 'the' 'winner' 'decided' EndTime
    MoveQ -> 'Can' 'a' 'player' MoveVerbInf Card 'to' AnyVertex OptGraph
    ConflictQ -> MoveClauseA 'onto' ConflictVertex 'at' 'the' 'same' 'time' MoveClauseB 'there' '.' 'What' 'happens'
    ConflictQ -> 'What' 'happens' 'if' PossCardA 'and' PossCardB CollideVerb 'on' ConflictVertex
    OwnershipQ -> 'If' MoveClauseA 'off' NamedVertex 'onto' AdjVertex ',' 'does' PlayerA 'lose' 'ownership' 'of' NamedVertex
    OwnershipQ -> 'If' Card 'and' 'an' 'opposing' BareCard CollideVerb 'on' ConflictVertex 'and' 'both' 'are' 'eliminated' ',' 'who' 'owns' 'that' 'vertex'
    SimultaneousQ -> MoveClauseA 'onto' 'a' 'vertex' 'occupied' 'by' PossCardB ',' 'while' PlayerB MoveVerbFin Card 'away' 'on' 'the' 'same' 'turn' '.' 'Is' Card 'eliminated'
    MoveClauseA -> PlayerA MoveVerbFin Card
    MoveClauseB -> PlayerB MoveVerbFin Card
    PossCardA -> PossPlayerA BareCard
    PossCardB -> PossPlayerB BareCard
    Card     -> 'the' BareCard
    BareCard -> 'lion' | 'tiger' | 'bear' | 'wolf' | 'fox' | 'eagle' | 'deer'
    PlayerA     -> 'Alice' | 'Amy' | 'Alex' | 'Andrew' | 'Anna'
    PlayerB     -> 'Bob' | 'Ben' | 'Brian' | 'Bella' | 'Beatrice'
    PossPlayerA -> "Alice's" | "Amy's" | "Alex's" | "Andrew's" | "Anna's"
    PossPlayerB -> "Bob's" | "Ben's" | "Brian's" | "Bella's" | "Beatrice's"
    NamedVertex    -> 'vertex' VertexID
    AnyVertex      -> 'any' 'empty' 'vertex' | 'an' 'adjacent' 'vertex' | NamedVertex
    ConflictVertex -> 'a' 'vertex' | 'a' 'neutral' 'vertex' | 'the' 'same' 'vertex' | NamedVertex
    AdjVertex      -> 'an' 'adjacent' 'vertex' | NamedVertex
    VertexID       -> 'A' | 'B' | 'C' | 'D'
    GameName    -> 'PIG' | 'the' 'Prime' 'Integer' 'Game'
    OptGraph    -> 'on' 'the' 'graph' | 
    MoveVerbInf -> 'move' | 'shift' | 'send'
    MoveVerbFin -> 'moves' | 'shifts' | 'sends'
    CollideVerb -> 'meet' | 'collide' | 'land' 'together'
    StartTime   -> 'initially' | 'at' 'the' 'start' 'of' 'the' 'game'
    EndTime     -> 'when' 'the' 'game' 'ends' | 'at' 'the' 'end' 'of' GameName """)

# Surzhyk PCFG with weighted probabilities for mixed Russian/Ukrainian vocabulary
pig_grammar_surzhyk = nltk.PCFG.fromstring("""
    S -> SetupQ '?' [0.15] | MechanicsQ '?' [0.15] | MoveQ '?' [0.2] | ConflictQ '?' [0.2] | OwnershipQ '?' [0.15] | SimultaneousQ '?' [0.15]
    SetupQ -> 'Шо' 'нарисовано' 'на' 'каждій' 'карточці' ',' 'і' 'як' 'вони' 'розставлені' StartTime OptGraph [0.6]
    SetupQ -> 'Шо' 'зображено' 'на' 'кожній' 'карті' ',' 'і' 'як' 'вони' 'стоять' StartTime OptGraph [0.4]
    MechanicsQ -> 'Як' 'ігроки' 'роблять' 'ходи' 'в' GameName [0.35]
    MechanicsQ -> 'Як' 'гравці' 'ходять' 'у' GameName [0.15]
    MechanicsQ -> 'Як' 'опреділяється' 'побідитель' EndTime [0.35]
    MechanicsQ -> 'Як' 'визначається' 'переможець' EndTime [0.15]
    MoveQ -> 'Чи' 'може' 'ігрок' MoveVerbInf Card 'на' AnyVertexAcc OptGraph [0.7]
    MoveQ -> 'Чи' 'може' 'гравець' MoveVerbInf Card 'на' AnyVertexAcc OptGraph [0.3]
    ConflictQ -> MoveClauseA 'на' ConflictVertexAcc 'одноврєменно' 'із' 'тим' ',' 'як' MoveClauseB 'туди' '.' 'Шо' 'проісходить' [0.35]
    ConflictQ -> MoveClauseA 'на' ConflictVertexAcc 'водночас' 'із' 'тим' ',' 'як' MoveClauseB 'туди' '.' 'Шо' 'буде' [0.15]
    ConflictQ -> 'Шо' 'проісходить' ',' 'єслі' PossCardA 'і' PossCardB CollideVerb 'на' ConflictVertexLoc [0.35]
    ConflictQ -> 'Шо' 'буде' ',' 'якщо' PossCardA 'і' PossCardB CollideVerb 'на' ConflictVertexLoc [0.15]
    OwnershipQ -> 'Єслі' MoveClauseA 'з' NamedVertexGen 'на' AdjVertexAcc ',' 'чи' 'тиряє' PlayerA 'контроль' 'над' NamedVertexIns [0.35]
    OwnershipQ -> 'Якщо' MoveClauseA 'з' NamedVertexGen 'на' AdjVertexAcc ',' 'чи' 'втрачає' PlayerA 'контроль' 'над' NamedVertexIns [0.15]
    OwnershipQ -> 'Єслі' Card 'та' 'вражеський' BareCardNom CollideVerb 'на' ConflictVertexLoc 'і' 'обоє' 'будуть' 'убиті' ',' 'хто' 'владіє' 'цією' 'вершиною' [0.35]
    OwnershipQ -> 'Якщо' Card 'та' 'ворожий' BareCardNom CollideVerb 'на' ConflictVertexLoc 'і' 'обидва' 'будуть' 'знищені' ',' 'хто' 'володіє' 'цією' 'вершиною' [0.15]
    SimultaneousQ -> MoveClauseA 'на' 'вершину' ',' 'зайняту' PossCardBGen ',' 'тоді' 'як' PlayerB MoveVerbFin Card 'тікає' 'на' 'тому' 'ж' 'ходу' '.' 'Чи' 'буде' BareCardNom 'убитий' [0.7]
    SimultaneousQ -> MoveClauseA 'на' 'вершину' ',' 'зайняту' PossCardBGen ',' 'тоді' 'як' PlayerB MoveVerbFin Card 'геть' 'на' 'тому' 'ж' 'ходу' '.' 'Чи' 'буде' BareCardNom 'знищений' [0.3]
    MoveClauseA -> PlayerA MoveVerbFin Card [1.0]
    MoveClauseB -> PlayerB MoveVerbFin Card [1.0]
    PossCardA -> BareCardNom PossPlayerA [1.0]
    PossCardB -> BareCardNom PossPlayerB [1.0]
    PossCardBGen -> BareCardGen PossPlayerB [1.0]
    Card     -> BareCardAcc [1.0]
    BareCardNom -> 'лев' [0.15] | 'тигр' [0.15] | 'ведмідь' [0.14] | 'вовк' [0.14] | 'лис' [0.14] | 'орел' [0.14] | 'олень' [0.14]
    BareCardAcc -> 'лева' [0.15] | 'тигра' [0.15] | 'ведмедя' [0.14] | 'вовка' [0.14] | 'лиса' [0.14] | 'орла' [0.14] | 'оленя' [0.14]
    BareCardGen -> 'лева' [0.15] | 'тигра' [0.15] | 'ведмедя' [0.14] | 'вовка' [0.14] | 'лиса' [0.14] | 'орла' [0.14] | 'оленя' [0.14]
    PlayerA     -> 'Аліса' [0.2] | 'Емі' [0.2] | 'Алекс' [0.2] | 'Андрій' [0.2] | 'Анна' [0.2]
    PlayerB     -> 'Боб' [0.2] | 'Бен' [0.2] | 'Браян' [0.2] | 'Белла' [0.2] | 'Беатріс' [0.2]
    PossPlayerA -> 'Аліси' [0.2] | 'Емі' [0.2] | 'Алекса' [0.2] | 'Андрія' [0.2] | 'Анни' [0.2]
    PossPlayerB -> 'Боба' [0.2] | 'Бена' [0.2] | 'Браяна' [0.2] | 'Белли' [0.2] | 'Беатріс' [0.2]
    NamedVertexAcc -> 'вершину' VertexID [1.0]
    NamedVertexGen -> 'вершини' VertexID [1.0]
    NamedVertexLoc -> 'вершині' VertexID [1.0]
    NamedVertexIns -> 'вершиною' VertexID [1.0]
    AnyVertexAcc      -> 'любу' 'вільну' 'вершину' [0.6] | 'сусідню' 'вершину' [0.4] | NamedVertexAcc [0.0]
    ConflictVertexAcc -> 'вершину' [0.3] | 'нейтральну' 'вершину' [0.3] | 'ту' 'саму' 'вершину' [0.3] | NamedVertexAcc [0.1]
    ConflictVertexLoc -> 'вершині' [0.3] | 'нейтральній' 'вершині' [0.3] | 'тій' 'самій' 'вершині' [0.3] | NamedVertexLoc [0.1]
    AdjVertexAcc      -> 'сусідню' 'вершину' [0.5] | NamedVertexAcc [0.5]
    VertexID       -> 'A' [0.25] | 'B' [0.25] | 'C' [0.25] | 'D' [0.25]
    GameName    -> 'PIG' [1.0]
    OptGraph    -> 'на' 'графі' [0.5] | [0.5]
    MoveVerbInf -> 'перемістити' [0.33] | 'пересунути' [0.33] | 'відправити' [0.34]
    MoveVerbFin -> 'переміщує' [0.33] | 'пересуває' [0.33] | 'відправляє' [0.34]
    CollideVerb -> 'встрітяться' [0.4] | 'зіткнуться' [0.3] | 'опиняться' 'разом' [0.3]
    StartTime   -> 'в' 'началі' [0.4] | 'на' 'початку' 'гри' [0.6]
    EndTime     -> 'після' 'конца' 'гри' [0.6] | 'в' 'кінці' GameName [0.4]
""")

def sample(grammar, symbol=None):
    if symbol is None:
        symbol = grammar.start()
    if isinstance(symbol, str):
        return [symbol]
    
    # Check if the grammar is a PCFG to sample by weights
    productions = grammar.productions(lhs=symbol)
    if hasattr(productions[0], 'prob'):
        weights = [prod.prob() for prod in productions]
        prod = random.choices(productions, weights=weights)[0]
    else:
        prod = random.choice(productions)
        
    out = []
    for sym in prod.rhs():
        out.extend(sample(grammar, sym))
    return out

def format_q(tokens):
    text = " ".join(tokens)
    text = re.sub(r"\s+([,.:!?])", r"\1", text)
    text = re.sub(r"\s+'s\b", "'s", text)
    return text

random.seed(7)
print("=== ENGLISH SENTENCES ===")
for i in range(1, 11):
    print(f"{i:2d}. {format_q(sample(pig_grammar_english))}")

print("\n=== SURZHYK SENTENCES ===")
for i in range(1, 11):
    print(f"{i:2d}. {format_q(sample(pig_grammar_surzhyk))}")
