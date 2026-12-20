# =============================================================================
# EXPLANATIONS OF redone.py (comments only, no code)
# Follows the order of the original file; each step matches a line or small
# group of lines.
# =============================================================================


# -----------------------------------------------------------------------------
# IMPORTS
# -----------------------------------------------------------------------------
# 1. The first import brings in one function, "merge", from the heapq module,
#    so it can be used by its short name. It takes several already-sorted
#    inputs and lazily combines them into one sorted stream. It is used in
#    shadow_merge.
# 2. The second import brings in the whole heapq module, so its functions can
#    be reached with the module name in front. This is how "nsmallest" is used
#    in cryptic_sorter. Importing both ways is legal, just redundant.


# -----------------------------------------------------------------------------
# 1. bracket_validator
# -----------------------------------------------------------------------------
# BUG FIX: the original had a stray space inside the word that starts a
# function definition. Python cannot parse that, so the whole file would have
# failed with a syntax error before anything ran.
#
# 1. The function takes a string and promises to return True or False. The type
#    hints are documentation, not enforced rules.
# 2. The first step throws away every character that is not a bracket. A
#    generator walks through the string and keeps only the characters that are
#    one of the six bracket symbols, and the join glues them back into one
#    string. "a(b[c]d)e" becomes "([])".
# 3. The loop continues while at least one adjacent matching pair exists
#    somewhere in the string: round-and-round, square-and-square, or
#    curly-and-curly.
# 4. Inside the loop, all round pairs are deleted, then all square pairs, then
#    all curly pairs. Deleting an inner pair can expose an outer one: "([])"
#    becomes "()" and the next pass removes that too.
# 5. The function returns whether the string is now empty. Empty means
#    everything cancelled out, so the brackets were balanced and properly
#    nested. Leftovers, like a closing bracket with the wrong partner or an
#    unclosed opener, make the result False.


# -----------------------------------------------------------------------------
# 2. cryptic_sorter
# -----------------------------------------------------------------------------
# 1. The function takes a list of strings and returns a new list sorted by a
#    custom rule.
# 2. A helper function is defined inside it, usable only there. It builds a sort
#    key for one string, a tuple of three values. Python compares tuples left
#    to right, and the next value is only consulted if the previous ones tie.
# 3. The first value is the length, so shorter strings come first. The second
#    is the lowercase version, so ties are broken alphabetically while ignoring
#    case. The third is the number of vowels, counted by testing each letter
#    (True counts as 1) and adding them up. It only matters when two strings
#    are identical apart from case.
# 4. The last line asks heapq for the n smallest items, where n is the entire
#    list length. That gives the full list in ascending order, which is the
#    same result as a normal sort with a key. It just takes a roundabout route
#    through a heap.


# -----------------------------------------------------------------------------
# 3. echo_validator
# -----------------------------------------------------------------------------
# 1. This checks for a palindrome, ignoring case and anything that is not a
#    letter.
# 2. First it builds a list of lowercase letters only. Spaces, digits and
#    punctuation are filtered out. "A man, a plan" becomes just its letters,
#    in lowercase.
# 3. It returns True only if two conditions hold. There must be at least one
#    letter, otherwise an empty list or a string like "123!!" would count as a
#    palindrome since an empty list equals its own reverse. And the list must
#    equal its own reversal, which is a backwards walk through the list.


# -----------------------------------------------------------------------------
# 4. mirror_matrix
# -----------------------------------------------------------------------------
# 1. This flips a grid left to right.
# 2. A list comprehension visits each row and reverses it. A row like 1, 2, 3
#    becomes 3, 2, 1. The original matrix is untouched because reversing by
#    slicing creates new lists.


# -----------------------------------------------------------------------------
# 5. hidenp
# -----------------------------------------------------------------------------
# "Hidden" means every letter of the small string appears in the big one, in
# the same order, though not necessarily adjacent. "ace" is hidden in "abcde".
#
# 1. An iterator is created over the big string. It remembers its position,
#    hands out one character at a time, and never goes backwards.
# 2. The final check goes through each letter of the small string and asks
#    whether it can be found in the iterator. Searching an iterator consumes
#    it: Python pulls characters out one by one until it finds the letter, and
#    the iterator stays at that position.
# 3. Because the iterator never rewinds, each next letter must be found after
#    where the previous one was found. That is how the ordering rule is
#    enforced.
# 4. The function returns True only if every letter is found. A missing letter
#    gives False immediately. An empty small string gives True, since there is
#    nothing to find.


# -----------------------------------------------------------------------------
# 6. inter
# -----------------------------------------------------------------------------
# 1. This builds the intersection of two strings, with no duplicates, in the
#    order of the first string.
# 2. It starts with an empty result string.
# 3. It walks through the first string left to right. For each character, it
#    keeps it only if the character is in the second string and is not already
#    in the result. The second condition prevents duplicates.
# 4. Kept characters are appended, so the result follows the order in which
#    each shared letter first appears in the first string.


# -----------------------------------------------------------------------------
# 7. number_base_converter
# -----------------------------------------------------------------------------
# 1. The function converts a number written as a string from one base to
#    another.
# 2. A string holds all possible digit symbols in value order: 0 to 9, then
#    A (10) through Z (35). This supports bases up to 36.
# 3. BUG FIX: the validation originally used a chained comparison that means
#    "at least 2 AND at least 36". That is only true for bases of 36 and
#    above, so bases like 2, 10 and 16 were rejected. It should check that the
#    base is between 2 and 36. If either base is out of range, or the input
#    string is empty, the function returns the error marker.
# 4. Phase one converts the input into a normal integer. Start at zero and go
#    through the digits left to right.
# 5. For each character, its value is looked up by finding its position in the
#    digit string, after uppercasing so lowercase input works. A symbol not
#    found gives minus one.
# 6. Any invalid symbol, or any digit too large for the source base (a 9 in
#    base 8, a G in base 16), returns the error marker.
# 7. Each digit is folded in by multiplying the running total by the base and
#    adding the new digit's value. For "1A" in base 16, you get 1 first, then
#    1 times 16 plus 10, which is 26.
# 8. Phase two turns the integer into a string in the target base. It starts
#    with an empty result and loops while the number is non-zero.
# 9. Each pass does a combined division that gives a quotient and remainder.
#    The number becomes the quotient, and the remainder is the last digit in
#    the target base.
# 10. The remainder is converted to its symbol and placed at the front of the
#     result. Remainders come out from least to most significant, so putting
#     each at the front gives the correct reading order.
# 11. If the input was zero, the loop never ran and the result is empty, so the
#     function falls back to returning "0".


# -----------------------------------------------------------------------------
# 8. pattern_tracker
# -----------------------------------------------------------------------------
# 1. This counts neighbouring character pairs that are both digits where the
#    second is exactly one more than the first.
# 2. Zipping the text with itself shifted by one position produces every pair
#    of neighbours. For "1234" the pairs are 1-2, 2-3 and 3-4.
# 3. For each pair, three things are tested: the first is a digit, the second
#    is a digit, and the second's numeric value equals the first's plus one.
#    The numeric test only runs after the digit checks pass, which prevents a
#    crash from converting a letter to a number.
# 4. The booleans are added up, with True counting as 1. "1234" gives 3, and
#    "a12b34" gives 2. A pair like 9 then 1 is not counted, since 1 is not
#    9 plus 1.


# -----------------------------------------------------------------------------
# 9. anagram
# -----------------------------------------------------------------------------
# 1. Both strings are lowercased and have their spaces removed so "Dormitory"
#    and "dirty room" compare fairly.
# 2. If the lengths differ after cleaning, it returns False immediately. This
#    also protects against the second string having extra letters that the
#    counting loop would never examine.
# 3. The loop goes through every character of the first string and compares how
#    many times it occurs in each string. Any difference means it is not an
#    anagram.
# 4. If every letter has equal counts and the lengths match, the second string
#    cannot contain anything else, so it returns True.


# -----------------------------------------------------------------------------
# 10. shadow_merge
# -----------------------------------------------------------------------------
# 1. This merges two sorted lists into one sorted list.
# 2. The imported merge function assumes both inputs are already sorted. It
#    repeatedly compares the front items of each and yields the smaller one,
#    which is the merge step of merge sort. It returns a lazy stream, so
#    wrapping it in a list forces it to produce everything. Merging 1, 3, 5
#    with 2, 4 gives 1, 2, 3, 4, 5.


# -----------------------------------------------------------------------------
# 11. string_permutation_checker
# -----------------------------------------------------------------------------
# 1. This checks whether one string is a rearrangement of the other.
# 2. Joining the two strings end to end means the loop visits every character
#    that appears in either one. For each character, it compares its count in
#    the first string with its count in the second.
# 3. Looking at characters from both strings matters. A letter that exists only
#    in the second string has count zero in the first, which is caught as a
#    mismatch.
# 4. Unlike the anagram function, case and spaces matter here. Lowercase "a"
#    and uppercase "A" are different characters, and a space is just another
#    character.
# 5. If every count matches, it returns True.


# -----------------------------------------------------------------------------
# 12. string_sculptor
# -----------------------------------------------------------------------------
# 1. This alternates lowercase and uppercase across the letters only.
# 2. It keeps an output string and a counter of how many letters have been
#    processed.
# 3. For each character, if it is a letter, the counter decides what happens.
#    Even positions (0, 2, 4) become lowercase, and odd positions (1, 3, 5)
#    become uppercase. The remainder after dividing by two is 0 for even,
#    which is falsy, so lowercase is chosen. For odd it is 1, so uppercase is
#    chosen.
# 4. The counter only increases on letters, so spaces and punctuation do not
#    disturb the alternating rhythm.
# 5. Non-letters are copied unchanged and do not advance the counter.
#    "hello world" becomes "hElLo WoRlD".


# -----------------------------------------------------------------------------
# 13. twist_sequence
# -----------------------------------------------------------------------------
# 1. This rotates a list to the right by k positions.
# 2. An empty list returns an empty list immediately. It cannot be rotated, and
#    it would otherwise cause a division by zero on the next step.
# 3. The shift is reduced to the remainder after dividing by the list length.
#    Rotating by the full length returns to the start, so only the remainder
#    matters. This also shrinks huge values, and in Python a negative value
#    becomes a valid positive one, which means a left rotation works too.
# 4. The list is cut into two parts and swapped. The last k items move to the
#    front, and everything before them goes to the back. [1, 2, 3, 4, 5] with
#    k = 2 becomes [4, 5, 1, 2, 3].
# 5. If k is zero, the "last items" part is empty and the other part is the
#    entire list, so the list is unchanged.


# -----------------------------------------------------------------------------
# 14. whisper_cipher (Caesar cipher)
# -----------------------------------------------------------------------------
# 1. The function builds the encrypted text in an output string, going through
#    each character.
# 2. If the character is a lowercase letter (tested by checking that it falls
#    between "a" and "z", since letters have consecutive character codes), it
#    is shifted like this:
#      - convert it to its position in the alphabet, 0 to 25
#      - add the shift
#      - wrap around with the remainder after dividing by 26, which also
#        handles negative shifts
#      - convert back to a real character code and then to the character itself
# 3. Uppercase letters use the same steps with "A" as the base, so uppercase
#    stays uppercase.
# 4. Everything else (digits, spaces, punctuation) is copied untouched.
#    Shifting "Abc xyz" by 3 gives "Def abc".
