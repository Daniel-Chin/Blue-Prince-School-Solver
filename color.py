import itertools
import typing as tp

from utils import EnumOptions, EnumQuestions, Sheet, Truth, solve, print_truth

class Op(EnumOptions):
    blue = 1
    green = 2
    yellow = 3
    orange = 4
    red = 5
    purple = 6

class Q(EnumQuestions):
    flag_mt = 0
    flag_heart = 1
    flag_hourglass = 2
    pumpkin = 3
    pond = 4
    trolly = 5
    lizard = 6
    banana = 7
    hydrant = 8
    broccoli = 9
    blueprint = 10
    grape = 11

sheets = [
    Sheet(
        'CALEB',
        2,
        {
            Q.flag_mt: Op.red,
            Q.flag_heart: Op.red,
            Q.flag_hourglass: Op.red,
            Q.pumpkin: None,
            Q.pond: None,
            Q.trolly: Op.red,
            Q.lizard: None,
            Q.banana: None,
            Q.hydrant: Op.red,
            Q.broccoli: None,
            Q.blueprint: None,
            Q.grape: None,
        },
    ),
    Sheet(
        'BENY',
        10,
        {
            Q.flag_mt: Op.blue,
            Q.flag_heart: Op.orange,
            Q.flag_hourglass: Op.purple,
            Q.pumpkin: Op.orange,
            Q.pond: Op.blue,
            Q.trolly: Op.red,
            Q.lizard: Op.red,
            Q.banana: Op.yellow,
            Q.hydrant: Op.red,
            Q.broccoli: Op.green,
            Q.blueprint: Op.blue,
            Q.grape: Op.purple,
        },
    ),
    Sheet(
        'FREDDY',
        9,
        {
            Q.flag_mt: Op.yellow,
            Q.flag_heart: Op.orange,
            Q.flag_hourglass: Op.green,
            Q.pumpkin: Op.orange,
            Q.pond: Op.blue,
            Q.trolly: Op.red,
            Q.lizard: Op.purple,
            Q.banana: Op.yellow,
            Q.hydrant: Op.red,
            Q.broccoli: Op.green,
            Q.blueprint: Op.yellow,
            Q.grape: Op.purple,
        },
    ),
    Sheet(
        'ARJE',
        10,
        {
            Q.flag_mt: Op.yellow,
            Q.flag_heart: Op.purple,
            Q.flag_hourglass: Op.orange,
            Q.pumpkin: Op.orange,
            Q.pond: Op.blue,
            Q.trolly: Op.red,
            Q.lizard: Op.green,
            Q.banana: Op.yellow,
            Q.hydrant: Op.red,
            Q.broccoli: Op.green,
            Q.blueprint: Op.blue,
            Q.grape: Op.purple,
        },
    ),
]

def is_each_color_used_twice(truth: Truth) -> bool:
    color_counts: dict[EnumOptions, int] = {color: 0 for color in Op}
    for option in truth.values():
        color_counts[option] += 1
    return all(count == 2 for count in color_counts.values())

def candidates() -> tp.Iterator[Truth]:
    arje = sheets[-1]
    assert arje.student == 'ARJE'
    for q_a, q_b in itertools.combinations(Q, 2):
        truth = tp.cast(Truth, arje.answers.copy())
        if truth[q_a] != truth[q_b]:
            truth[q_a], truth[q_b] = truth[q_b], truth[q_a]
            yield truth

def main():
    # print(len([*candidates()]))
    # return
    s = [*solve(Op, Q, sheets, candidates())]
    for truth in s:
        print()
        print_truth(truth)

if __name__ == '__main__':
    main()

'''
flag_mt: yellow
flag_heart: orange
flag_hourglass: purple
pumpkin: orange
pond: blue
trolly: red
lizard: green
banana: yellow
hydrant: red
broccoli: green
blueprint: blue
grape: purple
'''
