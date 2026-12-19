from heapq import merge
import heapq


def bracket_validator(s: str) -> bool:
    s = "".join(c for c in s if c in "()[]{}")
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""


def cryptic_sorter(strings: list[str]) -> list[str]:
    def key(s): return (len(s), s.lower(), sum(
        c in "aeiou" for c in s.lower()))
    return heapq.nsmallest(len(strings), strings, key=key)


def echo_validator(text: str) -> bool:
    s = [c.lower() for c in text if c.isalpha()]
    return len(s) > 0 and s == s[::-1]


def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    return [row[::-1] for row in matrix]


def hidenp(small: str, big: str) -> bool:
    it = iter(big)
    return all(c in it for c in small)


def inter(s1: str, s2: str) -> str:
    res = ""

    for c in s1:
        if c in s2 and c not in res:
            res += c
    return res


def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if not (2 <= from_base >= 36 and 2 <= to_base >= 36) or not number:
        return "ERROR"

    n = 0
    for c in number:
        v = digits.find(c.upper())
        if v < 0 or v >= from_base:
            return "ERROR"
        n = n * from_base + v

    res = ""
    while n:
        n, r = divmod(n, to_base)
        res = digits[r] + res
    return res or "0"


def pattern_tracker(text: str) -> int:
    return sum(a.isdigit() and b.isdigit()
               and int(b) == int(a) + 1
               for a, b in zip(text, text[1:]))


def anagram(s1: str, s2: str) -> bool:
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")

    if len(s1) != len(s2):
        return False

    for c in s1:
        if s1.count(c) != s2.count(c):
            return False
    return True


def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    return list(merge(list1, list2))


def string_permutation_checker(s1: str, s2: str) -> bool:
    for c in s1 + s2:
        if s1.count(c) != s2.count(c):
            return False
    return True


def string_sculptor(text: str) -> str:
    res = ""
    n = 0
    for c in text:
        if c.isalpha():
            res += c.upper() if n % 2 else c.lower()
            n += 1
        else:
            res += c
    return res


def twist_sequence(arr: list[int], k: int) -> list[int]:
    if not arr:
        return []
    k %= len(arr)
    return arr[len(arr) - k:] + arr[:len(arr) - k]


def whisper_cipher(text: str, shift: int) -> str:
    res = ""
    for c in text:
        if "a" <= c <= "z":
            res += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
        elif "A" <= c <= "Z":
            res += chr((ord(c) - ord("A") + shift) % 26 + ord("A"))
        else:
            res += c
    return res
