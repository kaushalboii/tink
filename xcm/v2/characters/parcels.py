"""Offerings seen twice, first in the donors' hands and then inside the hamper."""
from math import sin

from xcm.engine.brush import place
from .strokes import K, W, RED, hair, mark, oval, shape, wash

SLATE = 0x544E55
PALE = 0xD5D1D0


def greens(c):
    for i in (-1, 0, 1):
        with place(c, i*13, i*6, 1, -4+12*i):
            shape(c, "42 7 C0 12 -39 5 -39 -2 Q-61 -20 -35 -24 Q-35 -39 -13 -28 "
                  "Q4 -31 17 -16 Q31 -14 42 7", wash(30, 7, -27, -21, W, 0xBDB9BC, PALE), 1.7)
            hair(c, (41, 6, -7, 1, -24, -24, -42, -18), SLATE, 1.8, 2)
            hair(c, (21, 0, 2, -2, -8, -19, -12, -22), SLATE, 1.3)


def bolts(c):
    for i in (0, 1):
        with place(c, 6*i, -23*i, 1, 9*i-3):
            shape(c, "-65 -9 C-49 -22 64 -9 66 -5 Q71 3 63 10 L-58 14 "
                  "Q-75 11 -65 -9Z", wash(-46, -7, 53, 11, 0x9A9497, SLATE, 0xC1BAB8), 2)
            mark(c, "-65 -6 Q-52 -11 -17 -6 Q-53 -8 -57 -3 Q-48 4 31 4 "
                 "Q10 9 -54 7 Q-61 4 -65 -6")
            mark(c, "26 -11 L37 -10 L31 11 L18 12Z", PALE, a=204)


def folded_cloth(n):
    """The same point on the top layer for the donor and the receiver."""
    return 7,-20,.9,1+2*sin(n*.31)


def logs(c):
    for i, j in ((1, -2), (4, -1), (-8, 1), (0, 0)):
        with place(c, i, 11*j, 1, -3*j):
            shape(c, "-83 -7 L76 -10 L84 -2 L76 10 L-81 12Z",
                  wash(-72, -11, 18, 22, 0xA09997, SLATE, 0x635B60), 1.65)
            hair(c, (-63, -4, -8, -2, 17, -5, 67, -6), W, 2, 2, 107)
            shape(c, "-83 -7 L-67 -10 L-58 -1 L-66 12 L-82 11 L-90 0Z", SLATE, 2)
            mark(c, "-78 -2 L-70 3 L-68 -3", K, 1.7)
    for x in (-24, 27):
        with place(c, x, 0):
            shape(c, "-6 -30 Q-13 -7 -5 22 L4 22 Q-4 -2 2 -31Z", 0x928A8A, 1.9)
            hair(c, (-1, -28, -5, -7, -5, 1, -1, 20), W, 1.3)


def hen(c, n):
    with place(c, 0, 0, 1, 3*sin(.42*n)):
        for i in range(3):
            hair(c, (17, -4, 42, -9-i*4, 43, -41+i*6, 61, -23+i*8), K, 9, 2)
        shape(c, "-40 -7 Q-56 -26 -40 -40 Q-31 -48 -22 -35 L-11 -24 "
              "Q3 -32 28 -21 Q33 1 16 4 Q-37 8 -40 -7", wash(-12, -23, -14, 2, W, 0xD3CECD), 2)
        shape(c, "-43 -37 L-56 -39 L-47 -32", W, 1.3)
        for j in range(3):
            oval(c, -36+5*j, -43, 4, 6, RED)
            hair(c, (25, -20+j*4, 3, -25+j*6, -11, -21+j*6, 7, -12+j*4), K, 6, 2)
        oval(c, -45, -27, 4, 5, RED)
        oval(c, -36, -34, 3.4, 3.4, K)
        oval(c, -35, -35, 1, 1, W)
        mark(c, "-36 -27 L-30 -29 M-34 -22 L-28 -24", K, 1.7)


def branch(c):
    for start, x, y, turn in ((1, -83, -71, 2), (-14, -121, -34, -8), (-34, -66, -79, 10)):
        hair(c, (start, 1, -49, -54, x+29, y+16, x, y), K, 4, 2)
        with place(c, x+21, y+13, 1, turn):
            mark(c, "0 0 L-5 -28 M-1 -9 L-15 -17", K, 1.5)
            for j in range(3):
                oval(c, -8-j*7, -24+j*6, 4, 3, RED, 160)


def stack(c, n):
    if n >= 1904:
        with place(c, 0, -12, .8, -9):
            greens(c)
    if n >= 1937:
        with place(c, *folded_cloth(n)):
            bolts(c)
    if n >= 1989:
        with place(c, -57, -73):
            branch(c)
        with place(c, -3, -83, 1.16, -4+2*sin(n*.21)):
            logs(c)
        with place(c, -9, -138, 1, 8):
            shape(c, "-66 -21 Q-74 -8 -66 31 L58 28 Q68 2 51 -23Z",
                  wash(-61, 0, 44, 4, PALE, 0x948E92, PALE), 2.5)
            hair(c, (-16, -19, -10, 0, -19, 22, -11, 29), SLATE, 2.7)
            hair(c, (11, -19, 8, -1, 13, 9, 6, 28), SLATE, 3.7)
        with place(c, -13, -157, 1.02, 4):
            hen(c, n)
        with place(c, 48, -131, .87, -8):
            shape(c, "-26 -13 L-18 -25 L-13 -15 Q-3 -30 10 -15 L21 -23 "
                  "L20 -14 Q39 18 3 21 Q-34 23 -26 -13", PALE, 2)
            for i in (-1, 1):
                oval(c, i*9, -4, 8, 8, W)
                oval(c, i*9, -4, 8, 8, K, 255, 1.7)
                oval(c, i*9, -3, 3, 4, K)
                hair(c, (i*14, 5, i*19, 2, i*24, 9, i*28, 1), K, 2)
            mark(c, "-11 10 Q-3 11 0 4 Q4 11 12 10", K, 2)
