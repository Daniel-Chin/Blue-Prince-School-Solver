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

def print_truth(truth: Truth) -> None:
    for q, a in truth.items():
        print(f'{q.name}: {a.name}')

def all_candidates(Op: tp.Type[EnumOptions], Q: tp.Type[EnumQuestions]) -> tp.Iterator[Truth]:
    for options in itertools.product(Op, repeat=len(Q)):
        yield dict(zip(Q, options))

def solve(  # brute-force
    Op: tp.Type[EnumOptions],
    Q: tp.Type[EnumQuestions], 
    sheets: list[Sheet], 
    candidates: tp.Iterable[Truth] | None = None,
) -> tp.Iterator[Truth]:
    for truth in tqdm(list(
        candidates or all_candidates(Op, Q)
    )):
        for sheet in sheets:
            score = sum(1 for q in Q if truth[q] == sheet.answers[q])
            if score != sheet.score:
                break
        else:
            yield truth
