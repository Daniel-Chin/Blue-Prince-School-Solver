import typing as tp
import itertools
from enum import Enum
from dataclasses import dataclass

from tqdm import tqdm

EnumOptions   = Enum
EnumQuestions = Enum

Answers = dict[EnumQuestions, EnumOptions | None]
Truth = dict[EnumQuestions, EnumOptions]

@dataclass(frozen=True)
class Sheet:
    student: str
    score: int
    answers: Answers

def solve(  # brute-force
    Op: tp.Type[EnumOptions],
    Q: tp.Type[EnumQuestions], 
    sheets: list[Sheet], 
    extra_constraints: list[tp.Callable[[Truth], bool]] = [], 
) -> tp.Iterator[Truth]:
    for options in tqdm([*itertools.product(Op, repeat=len(Q))]):
        truth = dict(zip(Q, options))
        if not all(constraint(truth) for constraint in extra_constraints):
            continue
        for sheet in sheets:
            score = sum(1 for q in Q if truth[q] == sheet.answers[q])
            if score != sheet.score:
                break
        else:
            yield truth
