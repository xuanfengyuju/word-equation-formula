"""Third pass: build OMML XML tree from merged tokens."""

from lxml import etree

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
M = "{" + M_NS + "}"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{" + W_NS + "}"

XML_NS = "http://www.w3.org/XML/1998/namespace"


def _r(italic: bool = True, text: str = "") -> etree.Element:
    r = etree.Element(f"{M}r")
    if italic:
        rPr = etree.SubElement(r, f"{M}rPr")
        etree.SubElement(rPr, f"{M}i", val="1")
    t = etree.SubElement(r, f"{M}t")
    t.text = text
    t.set(f"{{{XML_NS}}}space", "preserve")
    return r


def _e(italic: bool = True, text: str = "") -> etree.Element:
    e = etree.Element(f"{M}e")
    e.append(_r(italic, text))
    return e


def build(merged_tokens: list) -> etree.Element:
    math_para = etree.Element(f"{M}oMathPara")
    math = etree.SubElement(math_para, f"{M}oMath")

    for tok in merged_tokens:
        ttype = tok[0]
        if ttype in ("word", "greek"):
            text = tok[1]
            italic = tok[2] if ttype == "word" else True
            e = etree.SubElement(math, f"{M}e")
            e.append(_r(italic, text))
        elif ttype == "op":
            e = etree.SubElement(math, f"{M}e")
            e.append(_r(False, tok[1]))
        elif ttype == "base_sub":
            _, base_text, sub_text, italic = tok
            e = etree.SubElement(math, f"{M}e")
            ssub = etree.SubElement(e, f"{M}sSub")
            etree.SubElement(ssub, f"{M}sSubPr")
            ssub.append(_e(italic, base_text))
            ssub.append(_e(True, sub_text))
        elif ttype == "base_sup":
            _, base_text, sup_text, italic = tok
            e = etree.SubElement(math, f"{M}e")
            ssup = etree.SubElement(e, f"{M}sSup")
            etree.SubElement(ssup, f"{M}sSupPr")
            ssup.append(_e(italic, base_text))
            ssup.append(_e(True, sup_text))
        elif ttype == "base_both":
            _, base_text, sub_text, sup_text, italic = tok
            e = etree.SubElement(math, f"{M}e")
            ssubsup = etree.SubElement(e, f"{M}sSubSup")
            etree.SubElement(ssubsup, f"{M}sSubSupPr")
            ssubsup.append(_e(italic, base_text))
            ssubsup.append(_e(True, sub_text))
            ssubsup.append(_e(True, sup_text))
        else:
            e = etree.SubElement(math, f"{M}e")
            e.append(_r(False, str(tok)))

    return math_para
