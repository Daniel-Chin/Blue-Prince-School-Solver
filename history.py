import itertools
import typing as tp

from utils import EnumOptions, EnumQuestions, Sheet, Truth, solve, print_truth

class Op(EnumOptions):
    a = 1
    b = 2
    c = 3
    d = 4

class Q(EnumQuestions):
    first_crowned = 0
    figure = 1
    sons = 2
    war = 3
    ally = 4
    flag = 5

sheets = [
    Sheet(
        'noah w.',
        4,
        {
            Q.first_crowned: Op.b,
            Q.figure: Op.c,
            Q.sons: Op.a,
            Q.war: Op.c,
            Q.ally: Op.a,
            Q.flag: Op.c,
        },
    ),
    Sheet(
        'Richard R.',
        4,
        {
            Q.first_crowned: Op.c,
            Q.figure: Op.b,
            Q.sons: Op.a,
            Q.war: Op.d,
            Q.ally: Op.b,
            Q.flag: Op.c,
        },
    ),
    Sheet(
        'COLE FORJA',
        4,
        {
            Q.first_crowned: Op.b,
            Q.figure: Op.c,
            Q.sons: Op.d,
            Q.war: Op.c,
            Q.ally: Op.b,
            Q.flag: Op.c,
        },
    ),
    Sheet(
        'KRIS',
        3,
        {
            Q.first_crowned: Op.a,
            Q.figure: Op.b,
            Q.sons: Op.a,
            Q.war: Op.b,
            Q.ally: Op.a,
            Q.flag: Op.c,
        },
    ),
]

def candidates() -> tp.Iterator[Truth]:
    for a1 in [Op.a, Op.b, Op.c]:
        for a2 in [Op.a, Op.b, Op.c]:
            a3 = Op.a
            a4 = Op.c
            a5 = Op.b
            for a6 in [Op.a, Op.b, Op.c]:
                yield {
                    Q.first_crowned: a1,
                    Q.figure: a2,
                    Q.sons: a3,
                    Q.war: a4,
                    Q.ally: a5,
                    Q.flag: a6,
                }

def main():
    # print(len([*candidates()]))
    # return
    s = [*solve(Op, Q, sheets, candidates())]
    for truth in s:
        print()
        print_truth(truth)

if __name__ == '__main__':
    main()
