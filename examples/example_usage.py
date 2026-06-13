"""Example usage of word-equation-formula."""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from word_equation_formula.tokenizer import tknz
from word_equation_formula.merger import mg
from word_equation_formula.builder import build


def demo():
    examples = [
        "E_i(k) = sum x_i^2",
        "dist(k)[i][j] = min(d_ij)",
        "S_j = b_1 X_1 + b_2 X_2 + e",
        "m1 + m2 = m3",
        "f(x) = ax^2 + bx + c",
    ]
    for expr in examples:
        tokens = tknz(expr)
        merged = mg(tokens)
        print(f"Input:  {expr}")
        print(f"Tokens: {tokens}")
        print(f"Merged: {merged}")
        print()


if __name__ == "__main__":
    demo()
