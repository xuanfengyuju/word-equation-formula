# Unicode mapping tables and constants for math formula detection.
#
# SUB: subscript Unicode characters -> plain ASCII equivalents
# SUP: superscript Unicode characters -> plain ASCII equivalents
# GRK: Greek alphabet characters (both cases)
# FUNC: function names that should NOT trigger bracket-subscript detection
# CIRCLED: circled digits 1-11

SUB = {
    "\u2080": "0", "\u2081": "1", "\u2082": "2", "\u2083": "3", "\u2084": "4",
    "\u2085": "5", "\u2086": "6", "\u2087": "7", "\u2088": "8", "\u2089": "9",
    "\u1D62": "i", "\u2C7C": "j", "\u2096": "k", "\u2097": "l", "\u2098": "m",
    "\u2099": "n", "\u209A": "p", "\u1D63": "r", "\u209B": "s", "\u209C": "t",
    "\u1D64": "u", "\u1D65": "v", "\u2090": "a", "\u2091": "e", "\u2095": "h",
    "\u208C": "=",
}

SUP = {
    "\u1D4F": "k", "\u2070": "0", "\u00B9": "1", "\u00B2": "2", "\u00B3": "3",
    "\u2074": "4", "\u2075": "5", "\u2076": "6", "\u2077": "7", "\u2078": "8",
    "\u2079": "9", "\u1D40": "T", "\u207B": "-", "\u207A": "+", "\u1D57": "t",
    "\u02B0": "h", "\u207D": "(", "\u207E": ")", "\u02E1": "l",
}

GRK = "\u03B2\u03B3\u03B1\u03B4\u03B5\u03B8\u03BB\u03BC\u03C1\u03C3\u03C6\u03C9\u03C8\u03C0\u03B7\u03B6\u03BE\u0393\u0394\u0398\u039B\u039E\u03A0\u03A3\u03A6\u03A8\u03A9"

FUNC = {
    "min", "max", "sign", "argmin", "argmax",
    "exp", "log", "tanh", "sin", "cos", "tan",
}

CIRCLED = set("\u2460\u2461\u2462\u2463\u2464\u2465\u2466\u2467\u2468\u2469\u246A")
