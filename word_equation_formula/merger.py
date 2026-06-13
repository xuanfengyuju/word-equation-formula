"""Second pass: merge sub/superscript tokens onto bases."""


def mg(tokens: list) -> list:
    merged = []
    for tok in tokens:
        ttype = tok[0]
        if ttype == "sub" and merged:
            last = merged[-1]
            lt = last[0]
            if lt in ("word", "greek"):
                merged[-1] = ("base_sub", last[1], tok[1], last[2] if lt == "word" else True)
            elif lt == "base_sub":
                merged[-1] = ("base_sub", last[1], last[2] + tok[1], last[3])
            elif lt == "base_sup":
                merged[-1] = ("base_both", last[1], tok[1], last[2], last[3])
            elif lt == "base_both":
                merged[-1] = ("base_both", last[1], last[2] + tok[1], last[3], last[4])
            else:
                merged.append(tok)
        elif ttype == "sup" and merged:
            last = merged[-1]
            lt = last[0]
            if lt in ("word", "greek"):
                merged[-1] = ("base_sup", last[1], tok[1], last[2] if lt == "word" else True)
            elif lt == "base_sup":
                merged[-1] = ("base_sup", last[1], last[2] + tok[1], last[3])
            elif lt == "base_sub":
                merged[-1] = ("base_both", last[1], last[2], tok[1], last[3])
            elif lt == "base_both":
                merged[-1] = ("base_both", last[1], last[2], last[3] + tok[1], last[4])
            elif lt == "op" and last[1] in ")]|":
                merged[-1] = ("base_sup", last[1], tok[1], False)
            else:
                merged.append(tok)
        else:
            merged.append(tok)
    return merged
