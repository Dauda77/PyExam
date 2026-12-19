# =============================================================================
# redone.py, fully commented, line by line
# =============================================================================
# NOTE: I fixed two real bugs while commenting. Each one is marked "FIX" in the
# comments, with what the original line said, so you can compare.
# =============================================================================

# `from heapq import merge` imports ONE function, `merge`, straight from the
# heapq module. It lets us call merge(...) directly, without writing heapq.merge.
# heapq.merge takes several ALREADY-SORTED inputs and lazily combines them into
# one sorted stream. We use it in shadow_merge below.
from heapq import merge

# `import heapq` imports the whole module, so we can also call heapq.nsmallest.
# Importing both styles is legal; it just means two ways of reaching heapq.
import heapq


# -----------------------------------------------------------------------------
# 1. bracket_validator
# -----------------------------------------------------------------------------
# FIX: the original line read `d ef bracket_validator...` (a stray space inside
# the keyword "def"). Python cannot parse that, so the whole file would crash
# with a SyntaxError before running anything.
# `def` starts a function definition. The name is bracket_validator.
# `s: str` means the parameter s should be a string (a hint, not enforced).
# `-> bool` means the function promises to return True or False.
def bracket_validator(s: str) -> bool:
    # Step 1: throw away every character that is NOT a bracket.
    # The generator expression `c for c in s if c in "()[]{}"` walks through the
    # string one character at a time and keeps only the bracket characters.
    # `"".join(...)` glues the kept characters back into one string.
    # Example: "a(b[c]d)e" becomes "([])".
    s = "".join(c for c in s if c in "()[]{}")

    # Step 2: repeatedly delete matching pairs that sit directly next to each
    # other. The loop continues as long as at least one "()" or "[]" or "{}"
    # still appears somewhere in the string.
    while "()" in s or "[]" in s or "{}" in s:
        # Remove all "()" pairs, then all "[]" pairs, then all "{}" pairs.
        # Each .replace(x, "") returns a NEW string with x deleted, and we chain
        # them. Deleting an inner pair can expose an outer pair: "([])" becomes
        # "()" after removing "[]", and the loop's next pass removes "()".
        s = s.replace("()", "").replace("[]", "").replace("{}", "")

    # Step 3: if everything cancelled out, the string is empty, which means the
    # brackets were balanced and properly nested. Anything left over (like "(]"
    # or "((") means a mismatch or an unclosed bracket, so the comparison gives
    # False.
    return s == ""


# -----------------------------------------------------------------------------
# 2. cryptic_sorter
# -----------------------------------------------------------------------------
# Takes a list of strings and returns a new list sorted by a custom rule.
def cryptic_sorter(strings: list[str]) -> list[str]:
    # A nested function: it exists only inside cryptic_sorter.
    # It builds the "sort key" for one string. Python sorts by comparing keys,
    # and tuples are compared element by element, left to right:
    #   1) len(s): shorter strings come first.
    #   2) s.lower(): if lengths tie, compare alphabetically, ignoring case.
    #   3) the vowel count: only used if the first two are identical (for
    #      example "Ab" vs "aB", which have the same lowercase form).
    # `sum(c in "aeiou" for c in s.lower())` counts vowels: each `c in "aeiou"`
    # is True (counts as 1) or False (counts as 0), and sum adds them up.
    def key(s): return (len(s), s.lower(), sum(
        c in "aeiou" for c in s.lower()))

    # heapq.nsmallest(n, items, key=...) returns the n smallest items in sorted
    # order. Asking for len(strings) of them means "all of them", so the result
    # is the full list sorted ascending. This behaves like sorted(strings,
    # key=key); it just takes a more roundabout route through a heap.
    return heapq.nsmallest(len(strings), strings, key=key)


# -----------------------------------------------------------------------------
# 3. echo_validator (is it a palindrome, ignoring case and non-letters?)
# -----------------------------------------------------------------------------
def echo_validator(text: str) -> bool:
    # Build a list of lowercase letters only. `c.isalpha()` is True for letters,
    # False for spaces, digits and punctuation, so those get filtered out.
    # "A man, a plan" turns into ['a','m','a','n','a','p','l','a','n'].
    s = [c.lower() for c in text if c.isalpha()]

    # Two conditions joined with `and`:
    #  - len(s) > 0: there must be at least one letter. Without this, an empty
    #    string (or "123!!") would count as a palindrome, because [] == [].
    #  - s == s[::-1]: `[::-1]` is a slice that walks the list backwards, so
    #    this compares the list with its own reversal. Equal means palindrome.
    return len(s) > 0 and s == s[::-1]


# -----------------------------------------------------------------------------
# 4. mirror_matrix (flip a 2D grid left-to-right)
# -----------------------------------------------------------------------------
def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    # A list comprehension that visits each row and reverses it with [::-1].
    # [[1,2,3],[4,5,6]] becomes [[3,2,1],[6,5,4]], like a vertical mirror
    # placed on the right side of the grid. The original matrix is untouched,
    # because slicing creates new lists.
    return [row[::-1] for row in matrix]


# -----------------------------------------------------------------------------
# 5. hidenp (is `small` hidden inside `big` as an ordered subsequence?)
# -----------------------------------------------------------------------------
# "Hidden" means: all letters of small appear in big, in the same order, but not
# necessarily next to each other. "ace" is hidden in "abcde".
def hidenp(small: str, big: str) -> bool:
    # iter(big) creates an ITERATOR over big: an object that remembers its
    # position and hands out one character at a time, never going backwards.
    it = iter(big)

    # all(...) is True only if every item of the generator is True.
    # For each character c of small, the test `c in it` runs. Checking
    # membership on an iterator CONSUMES it: Python pulls characters out of
    # `it` one by one until it finds c (then stops there) or runs out.
    # Because the iterator never rewinds, the next letter of small must be found
    # AFTER the position where the previous letter was found. That is exactly
    # what enforces the ordering. If any letter cannot be found, `in` returns
    # False and all() gives False. An empty `small` gives True (nothing to find).
    return all(c in it for c in small)


# -----------------------------------------------------------------------------
# 6. inter (intersection of two strings, no duplicates, order of s1)
# -----------------------------------------------------------------------------
def inter(s1: str, s2: str) -> str:
    # Start with an empty result string that we will grow.
    res = ""

    # Walk through s1 from left to right, one character at a time.
    for c in s1:
        # Keep c only if both are true:
        #  - c appears somewhere in s2 (it is common to both strings), and
        #  - c is NOT already in res (so each letter is added just once).
        if c in s2 and c not in res:
            # Append c to the end. The result therefore follows the order in
            # which each shared letter FIRST appears in s1.
            res += c

    # Example: inter("padinton", "paqefwtdjetyiytjneytjoeyjnejeyj") -> "padinto"
    return res


# -----------------------------------------------------------------------------
# 7. number_base_converter
# -----------------------------------------------------------------------------
# Converts `number` (a string) written in base from_base into base to_base.
def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    # All possible digit symbols, in value order: '0' is 0, 'A' is 10, 'Z' is 35.
    # That supports bases up to 36 (10 digits + 26 letters).
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Validate the bases and the input.
    # FIX: the original was `2 <= from_base >= 36 and 2 <= to_base >= 36`.
    # A chained comparison `2 <= x >= 36` means "2 <= x AND x >= 36", which is
    # True only for bases 36 and above. So valid bases like 2, 10 or 16 were
    # REJECTED. The intended check is "between 2 and 36", written `<= 36`.
    # `not (...)` flips it: if either base is out of range, or the number string
    # is empty (`not number` is True for ""), we return the error marker.
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36) or not number:
        return "ERROR"

    # Phase 1: turn the input string into a plain Python integer n (base 10
    # internally). Start from 0 and fold in digits from left to right.
    n = 0
    for c in number:
        # digits.find(...) returns the position of the symbol, which is its
        # numeric value, or -1 if it is not in the string. .upper() lets
        # lowercase input like "ff" work.
        v = digits.find(c.upper())
        # Reject symbols that do not exist (v < 0), or that are too big for the
        # source base (for example the digit 9 in base 8, or "G" in base 16).
        if v < 0 or v >= from_base:
            return "ERROR"
        # Classic positional update: shift everything one place left by
        # multiplying by the base, then add the new digit.
        # "1A" in base 16: 0*16+1 = 1, then 1*16+10 = 26.
        n = n * from_base + v

    # Phase 2: turn the integer n into a string in the target base.
    res = ""
    # The loop runs while n is non-zero (0 is falsy in Python).
    while n:
        # divmod(n, to_base) returns (quotient, remainder) in one step.
        # We reassign n to the quotient and r to the remainder. The remainder is
        # the LAST digit of n in the target base.
        n, r = divmod(n, to_base)
        # Convert the remainder into its symbol and put it at the FRONT of res.
        # Remainders arrive from least significant to most significant, so
        # prepending puts them in the correct reading order.
        res = digits[r] + res

    # If the number was 0, the loop never ran and res is still "" (falsy), so
    # `res or "0"` falls back to "0". Otherwise it returns res.
    return res or "0"


# -----------------------------------------------------------------------------
# 8. pattern_tracker (count adjacent digit pairs that go up by exactly 1)
# -----------------------------------------------------------------------------
def pattern_tracker(text: str) -> int:
    # zip(text, text[1:]) pairs each character with the one right after it:
    # for "1234" it yields ('1','2'), ('2','3'), ('3','4'). So (a, b) is always
    # a pair of neighbours.
    # For each pair, the expression computes a boolean:
    #   a.isdigit() and b.isdigit()  -> both are digits (skips letters, spaces)
    #   int(b) == int(a) + 1         -> the second is exactly one more than the
    #                                   first. This part only runs if the digit
    #                                   checks passed, thanks to short-circuit
    #                                   `and`, which prevents int("x") crashes.
    # sum(...) adds up the booleans (True counts as 1). "1234" gives 3,
    # "a12b34" gives 2. Note "91" is not counted: 1 is not 9+1.
    return sum(a.isdigit() and b.isdigit()
               and int(b) == int(a) + 1
               for a, b in zip(text, text[1:]))


# -----------------------------------------------------------------------------
# 9. anagram (same letters, ignoring case and spaces)
# -----------------------------------------------------------------------------
def anagram(s1: str, s2: str) -> bool:
    # Normalise both strings: lowercase everything and delete spaces, so
    # "Dormitory" and "dirty room" can be compared fairly.
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")

    # Quick rejection: anagrams must have exactly the same length once
    # normalised. This also guards against s2 having EXTRA letters that the
    # counting loop below would never look at.
    if len(s1) != len(s2):
        return False

    # For each character in s1, compare how many times it occurs in s1 versus
    # s2. .count(c) scans the string and returns the number of occurrences.
    # If any letter's counts differ, they are not anagrams.
    for c in s1:
        if s1.count(c) != s2.count(c):
            return False

    # Same length and every letter of s1 appears equally often in both. Since
    # lengths match, s2 cannot contain anything else, so it is an anagram.
    return True


# -----------------------------------------------------------------------------
# 10. shadow_merge (merge two sorted lists into one sorted list)
# -----------------------------------------------------------------------------
def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    # heapq.merge assumes both inputs are already sorted. It compares the front
    # items of each and yields the smaller one repeatedly, which is the merge
    # step of merge sort. It returns a lazy iterator (values produced on
    # demand), so list(...) forces it to produce everything into a real list.
    # [1,3,5] and [2,4] give [1,2,3,4,5].
    return list(merge(list1, list2))


# -----------------------------------------------------------------------------
# 11. string_permutation_checker (are the two strings rearrangements?)
# -----------------------------------------------------------------------------
def string_permutation_checker(s1: str, s2: str) -> bool:
    # s1 + s2 concatenates the strings, so the loop visits EVERY character that
    # appears in either one (with repeats, which is harmless).
    # For each character c, we compare its count in s1 and in s2.
    # Looking at characters from BOTH strings matters: a letter present only in
    # s2 gets count 0 in s1, which is a mismatch, so it is caught.
    # Unlike anagram(), case and spaces are significant here: "a" and "A" are
    # different characters, and a space is a character like any other.
    for c in s1 + s2:
        if s1.count(c) != s2.count(c):
            return False

    # Every character has the same count in both strings, which is the
    # definition of one being a permutation of the other.
    return True


# -----------------------------------------------------------------------------
# 12. string_sculptor (alternate lower/UPPER on letters only)
# -----------------------------------------------------------------------------
def string_sculptor(text: str) -> str:
    # res collects the output; n counts how many LETTERS we have processed.
    res = ""
    n = 0

    for c in text:
        if c.isalpha():
            # Even letter positions (0, 2, 4...) become lowercase, odd positions
            # (1, 3, 5...) become uppercase. `n % 2` is 0 (falsy) for even, so
            # the `else` branch lowercases; for odd it is 1 (truthy), so upper.
            res += c.upper() if n % 2 else c.lower()
            # Only advance the counter on letters, so spaces and punctuation do
            # not break the alternating rhythm.
            n += 1
        else:
            # Non-letters are copied unchanged and do NOT increase n.
            res += c

    # "hello world" -> "hElLo WoRlD"
    return res


# -----------------------------------------------------------------------------
# 13. twist_sequence (rotate a list to the right by k positions)
# -----------------------------------------------------------------------------
def twist_sequence(arr: list[int], k: int) -> list[int]:
    # An empty list cannot be rotated, and it would also make `k %= len(arr)`
    # crash with a division by zero, so we return early.
    if not arr:
        return []

    # Rotating by the list's length brings you back to the start, so only the
    # remainder matters. k %= len(arr) shrinks any k (even huge ones) into the
    # range 0..len-1. In Python, a negative k also becomes a valid positive one,
    # meaning a left rotation works too.
    k %= len(arr)

    # Slice the list into two parts and swap them:
    #  - arr[len(arr) - k:]  is the LAST k items. These move to the front.
    #  - arr[:len(arr) - k]  is everything before those. It goes to the back.
    # [1,2,3,4,5] with k=2: last two [4,5] + first three [1,2,3] = [4,5,1,2,3].
    # If k is 0, the first slice is arr[len:] which is empty, and the second is
    # the entire list, so the list comes back unchanged.
    return arr[len(arr) - k:] + arr[:len(arr) - k]


# -----------------------------------------------------------------------------
# 14. whisper_cipher (Caesar cipher: shift letters through the alphabet)
# -----------------------------------------------------------------------------
def whisper_cipher(text: str, shift: int) -> str:
    # res accumulates the encrypted text.
    res = ""

    for c in text:
        # Chained comparison "a" <= c <= "z" is True for lowercase letters
        # (characters compare by their code point, and a..z are consecutive).
        if "a" <= c <= "z":
            # Step by step:
            #  ord(c) - ord("a")        -> letter position 0..25 (a=0, b=1...)
            #  + shift                  -> move forward by the shift
            #  % 26                     -> wrap around after z back to a
            #                              (also handles negative shifts)
            #  + ord("a")               -> go back to a real character code
            #  chr(...)                 -> convert the code into the character
            res += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
        elif "A" <= c <= "Z":
            # Exactly the same idea for uppercase letters, using "A" as the base,
            # so uppercase stays uppercase.
            res += chr((ord(c) - ord("A") + shift) % 26 + ord("A"))
        else:
            # Digits, spaces and punctuation are left untouched.
            res += c

    # whisper_cipher("Abc xyz", 3) -> "Def abc"
    return res
