"""Unit tests for tokenizer, merger, and builder."""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from word_equation_formula.tokenizer import tknz
from word_equation_formula.merger import mg
from word_equation_formula.builder import build
from lxml import etree

passed = 0
failed = 0

def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        print(f"  FAIL: {name}")

# Tokenizer tests

def test_underscore_subscript():
    tokens = tknz("S_j")
    check("underscore S_j has sub j", ("sub", "j") in tokens)

def test_bracket_subscript():
    tokens = tknz("dist[i][j]")
    subs = [t[0] for t in tokens if t[0] == "sub"]
    check("bracket subscript: has 2 subs", len(subs) == 2)

def test_paren_subscript():
    tokens = tknz("dist(k)")
    check("paren subscript: has sub k", ("sub", "k") in tokens)

def test_function_not_subscript():
    tokens = tknz("min(x)")
    check("function not subscript: min found", any(t[0] == "word" and t[1] == "min" for t in tokens))

def test_operator():
    tokens = tknz("a=b")
    check("operator: has =", ("op", "=") in tokens)

def test_text_subscript():
    tokens = tknz("E_i(k)")
    check("text subscript: has sub i", ("sub", "i") in tokens)

# Merger tests

def test_merge_sub():
    tokens = [("word", "x", True), ("sub", "i")]
    merged = mg(tokens)
    check("merge sub: base_sub", merged[0][0] == "base_sub")
    check("merge sub: correct", merged[0][2] == "i")

def test_merge_sup():
    tokens = [("word", "x", True), ("sup", "2")]
    merged = mg(tokens)
    check("merge sup: base_sup", merged[0][0] == "base_sup")
    check("merge sup: correct", merged[0][2] == "2")

def test_merge_both():
    tokens = [("word", "x", True), ("sub", "i"), ("sup", "2")]
    merged = mg(tokens)
    check("merge both: base_both", merged[0][0] == "base_both")
    check("merge both: sub=i", merged[0][2] == "i")
    check("merge both: sup=2", merged[0][3] == "2")

# Builder tests

def test_build_xml():
    tokens = tknz("x_i")
    merged = mg(tokens)
    result = build(merged)
    xml = etree.tostring(result, encoding="unicode")
    check("build: oMathPara present", "oMathPara" in xml)
    check("build: sSub present", "sSub" in xml)

def test_build_word():
    result = build([("word", "hello", True)])
    xml = etree.tostring(result, encoding="unicode")
    check("build word: hello in output", "hello" in xml)

def test_build_sup():
    result = build([("base_sup", "x", "2", True)])
    xml = etree.tostring(result, encoding="unicode")
    check("build sup: sSup present", "sSup" in xml)

def test_build_both():
    result = build([("base_both", "x", "i", "2", True)])
    xml = etree.tostring(result, encoding="unicode")
    check("build both: sSubSup present", "sSubSup" in xml)

# Run tests
test_underscore_subscript()
test_bracket_subscript()
test_paren_subscript()
test_function_not_subscript()
test_operator()
test_text_subscript()
test_merge_sub()
test_merge_sup()
test_merge_both()
test_build_xml()
test_build_word()
test_build_sup()
test_build_both()

print(f"Results: {passed} passed, {failed} failed")
sys.exit(1 if failed > 0 else 0)
