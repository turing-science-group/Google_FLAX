import random
import re
import nltk

pig_grammar_english = nltk.CFG.fromstring("""
    S -> SetupQ '?' | MechanicsQ '?' | MoveQ '?' | ConflictQ '?' | OwnershipQ '?' | SimultaneousQ '?'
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
    EndTime     -> 'when' 'the' 'game' 'ends' | 'at' 'the' 'end' 'of' GameName
""")

pig_grammar_ukrainian = nltk.CFG.fromstring("""
    S -> SetupQ '?' | MechanicsQ '?' | MoveQ '?' | ConflictQ '?' | OwnershipQ '?' | SimultaneousQ '?'
    SetupQ -> 'Що' 'зображено' 'на' 'кожній' 'карті' ',' 'і' 'як' 'вони' 'розташовані' StartTime OptGraph
    MechanicsQ -> 'Як' 'гравці' 'роблять' 'ходи' 'в' GameName
    MechanicsQ -> 'Як' 'визначається' 'переможець' EndTime
    MoveQ -> 'Чи' 'може' 'гравець' MoveVerbInf Card 'на' AnyVertexAcc OptGraph
    ConflictQ -> MoveClauseA 'на' ConflictVertexAcc 'водночас' 'із' 'тим' ',' 'як' MoveClauseB 'туди' '.' 'Що' 'відбувається'
    ConflictQ -> 'Що' 'відбувається' ',' 'якщо' PossCardA 'і' PossCardB CollideVerb 'на' ConflictVertexLoc
    OwnershipQ -> 'Якщо' MoveClauseA 'з' NamedVertexGen 'на' AdjVertexAcc ',' 'чи' 'втрачає' PlayerA 'контроль' 'над' NamedVertexIns
    OwnershipQ -> 'Якщо' Card 'та' 'ворожий' BareCardNom CollideVerb 'на' ConflictVertexLoc 'і' 'обидва' 'будуть' 'знищені' ',' 'хто' 'володітиме' 'цією' 'вершиною'
    SimultaneousQ -> MoveClauseA 'на' 'вершину' ',' 'зайняту' PossCardBGen ',' 'тоді' 'як' PlayerB MoveVerbFin Card 'геть' 'на' 'тому' 'ж' 'ходу' '.' 'Чи' 'буде' BareCardNom 'знищений'
    MoveClauseA -> PlayerA MoveVerbFin Card
    MoveClauseB -> PlayerB MoveVerbFin Card
    PossCardA -> BareCardNom PossPlayerA
    PossCardB -> BareCardNom PossPlayerB
    PossCardBGen -> BareCardGen PossPlayerB
    Card     -> BareCardAcc
    BareCardNom -> 'лев' | 'тигр' | 'ведмідь' | 'вовк' | 'лис' | 'орел' | 'олень'
    BareCardAcc -> 'лева' | 'тигра' | 'ведмедя' | 'вовка' | 'лиса' | 'орла' | 'оленя'
    BareCardGen -> 'лева' | 'тигра' | 'ведмедя' | 'вовка' | 'лиса' | 'орла' | 'оленя'
    PlayerA     -> 'Аліса' | 'Емі' | 'Алекс' | 'Андрій' | 'Анна'
    PlayerB     -> 'Боб' | 'Бен' | 'Браян' | 'Белла' | 'Беатріс'
    PossPlayerA -> 'Аліси' | 'Емі' | 'Алекса' | 'Андрія' | 'Анни'
    PossPlayerB -> 'Боба' | 'Бена' | 'Браяна' | 'Белли' | 'Беатріс'
    NamedVertexAcc -> 'вершину' VertexID
    NamedVertexGen -> 'вершини' VertexID
    NamedVertexLoc -> 'вершині' VertexID
    NamedVertexIns -> 'вершиною' VertexID
    AnyVertexAcc      -> 'будь-яку' 'вільну' 'вершину' | 'сусідню' 'вершину' | NamedVertexAcc
    ConflictVertexAcc -> 'вершину' | 'нейтральну' 'вершину' | 'ту' 'саму' 'вершину' | NamedVertexAcc
    ConflictVertexLoc -> 'вершині' | 'нейтральній' 'вершині' | 'тій' 'самій' 'вершині' | NamedVertexLoc
    AdjVertexAcc      -> 'сусідню' 'вершину' | NamedVertexAcc
    VertexID       -> 'A' | 'B' | 'C' | 'D'
    GameName    -> 'PIG'
    OptGraph    -> 'на' 'графі' |
    MoveVerbInf -> 'перемістити' | 'пересунути' | 'відправити'
    MoveVerbFin -> 'переміщує' | 'пересуває' | 'відправляє'
    CollideVerb -> 'зустрінуться' | 'зіткнуться' | 'опиняться' 'разом'
    StartTime   -> 'на початку' | 'на початку гри'
    EndTime     -> 'після завершення гри' | 'в кінці' GameName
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
    text = re.sub(r"\s+([,.:!?])", r"\1", text)
    text = re.sub(r"\s+'s\b", "'s", text)
    return text

random.seed(7)
print("=== ENGLISH SENTENCES ===")
for i in range(1, 11):
    print(f"{i:2d}. {format_q(sample(pig_grammar_english))}")

print("\n=== UKRAINIAN SENTENCES ===")
for i in range(1, 11):
    print(f"{i:2d}. {format_q(sample(pig_grammar_ukrainian))}")
