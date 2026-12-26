#!/usr/bin/env python3
"""Sequence 521: reduced lengths of iterates of a signed morphism.

A -> B A b b,  B -> B B A A, where a=A^-1 and b=B^-1.
The image of an inverse letter is the inverse of its image.
Start with A; a(n) is the freely reduced length after n iterations.
"""
RULES = {1: (2, 1, -2, -2), 2: (2, 2, 1, 1)}
for letter in (1, 2):
    RULES[-letter] = tuple(-x for x in reversed(RULES[letter]))


def terms_direct(count=16):
    """First `count` terms by direct free reduction (a(0) first)."""
    word, out = [1], []
    for _ in range(count):
        out.append(len(word))
        nxt = []
        for letter in word:
            for image in RULES[letter]:
                if nxt and nxt[-1] == -image:
                    nxt.pop()
                else:
                    nxt.append(image)
        word = nxt
    return out


def terms_recurrence(count=31):
    """Extension by the observed order-4 recurrence (see README)."""
    out = [1, 4, 16, 46]
    while len(out) < count:
        out.append(4 * out[-1] - 5 * out[-2] + 4 * out[-3] - 2 * out[-4])
    return out[:count]


if __name__ == "__main__":
    direct = terms_direct()
    print("direct:    ", direct)
    print("recurrence:", terms_recurrence())
    assert direct == terms_recurrence(len(direct))
    print("OK: recurrence agrees with all direct terms")
