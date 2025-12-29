
Dieses Projekt implementiert ein **einfaches Perceptron** in Python, das verschiedene **logische Gatter** lernen kann.  
Das Training erfolgt mittels **Supervised Learning** und Gewichtsanpassung, bis alle Trainingsdaten korrekt klassifiziert werden.

Das implementierte **Perceptron** kann alle **linear separierbaren logischen Gatter** lernen.

# AND-Gatter
and_trainingsdata = [
    [0, 0, 0],
    [0, 1, 0],
    [1, 0, 0],
    [1, 1, 1]
]

# OR-Gatter
or_trainingsdata = [
    [0, 0, 0],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

# NAND-Gatter
nand_trainingsdata = [
    [0, 0, 1],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 0]
]

# NOR-Gatter
nor_trainingsdata = [
    [0, 0, 1],
    [0, 1, 0],
    [1, 0, 0],
    [1, 1, 0]
]

# XOR-Gatter (nicht linear separierbar)
xor_trainingsdata = [
    [0, 0, 0],
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 0]
]
