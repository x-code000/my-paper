from itertools import product

flip = lambda w: w.swapcase()          # letterwise inverse, order kept

def red(w):                            # free reduction (stack)
    s = []
    for c in w:
        if s and s[-1] == c.swapcase(): s.pop()
        else: s.append(c)
    return "".join(s)

def make_tau(rules):                   # tau(a^-1) = flip(tau(a))
    full = dict(rules, **{k.swapcase(): flip(v) for k, v in rules.items()})
    return lambda w: "".join(full[c] for c in w)

def holds(tau, maxlen=6):              # exhaustive check, words over A,a,B,b
    letters = "AaBb"
    return all(red(tau(w)) == red(tau(red(w)))
               for n in range(maxlen + 1)
               for w in map("".join, product(letters, repeat=n)))

if __name__ == "__main__":
    good = make_tau({"A": "ABA", "B": "aBa"})       # palindromic images
    bad  = make_tau({"A": "BAbb", "B": "BBAA"})     # sequence-521 rules
    print("palindrome images:", red("ABA"), red("aBa"))
    print("good, all words |w|<=6:", holds(good))
    print("521 counterexample w=Aa: red(tau(Aa)) =", red(bad("Aa")),
          "| red(tau(red(Aa))) =", repr(red(bad(red("Aa")))))
    print("521, all words |w|<=6:", holds(bad))
