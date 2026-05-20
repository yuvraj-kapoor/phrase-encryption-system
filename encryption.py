"""CSCA08: Fall 2025 -- Assignment 2: Phrase Encryption

Starter code.

This code is provided solely for the personal and private use of
students taking the CSC108/CSCA08 course at the University of
Toronto. Copying for purposes other than this use is expressly
prohibited. All forms of distribution of this code, whether as given
or with any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2022 Dominik Luszczynski, 
Jacqueline Smith, David Liu, and Anya Tafliovich

"""

import random
import hashlib
from copy import deepcopy
from typing import TypeVar

from constants import (ALL_CONSONANTS,
                       ALL_VOWELS,
                       TESTING,
                       VOWEL_VALUE,
                       CONSONANT_VALUE,
                       ASCII_MIN,
                       ASCII_RANGE,)

###############################################################
# The following matrices are given as examples to use
# in doctests
###############################################################

BINARY_3X3 = [[1, 1, 1], [1, 0, 0], [1, 1, 1]]

BINARY_3X4 = [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1]]

S_MATRIX = [["a", "a", "a"], ["a", "b", "b"], ["a", "a", "a"]]

S_MATRIX_UNIQUE = [["a", "b", "c"], ["x", "y", "z"]]

A_ENCRYPTED = [
    ["{", "x", "n", "c", "h", "e", "{", "{", "q", "e", "i"],
    ["t", "i", "f", "b", "f", "e", "v", "y", "{", "o", "l"],
    ["n", "e", "p", "e", "v", "l", "d", "j", "o", "r", "d"],
    ["t", "s", "f", "n", "o", "b", "o", "f", "e", "g", "r"],
    ["o", "s", "b", "b", "p", "p", "f", "j", "w", "r", "w"],
    ["n", "h", "{", "c", "s", "s", "x", "k", "m", "h", "x"],
    ["i", "i", "c", "d", "i", "o", "i", "k", "d", "w", "e"],
    ["h", "h", "z", "o", "c", "{", "o", "e", "h", "{", "u"],
    ["h", "w", "n", "z", "s", "g", "h", "w", "d", "r", "{"],
]

A_DECRYPTED = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 0, 0, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
]

A_FLIPPED = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 1, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 1, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 1, 0],
    [0, 0, 0, 0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
]

A_HASH = "4c713750846571d7000c821f5f320f8103181e005792cf37aa8adef94d29c5c9"

###############################################################

# The following type is used to specify that a list
# can contain either all int or all str
Element = TypeVar("Element", int, str)

###############################################################


def is_valid_matrix(matrix: list[list[Element]]) -> bool:
    """Return True if and only if the nested list
    matrix is a valid matrix. A matrix is valid 
    if and only if it is rectangular (same number of
    columns for every row).

    >>> is_valid_matrix([])
    True
    >>> is_valid_matrix(BINARY_3X3)
    True
    >>> is_valid_matrix([[1, 0], [1], [1, 0]])
    False
    """
    if matrix == []:
        return True
    first_len = len(matrix[0])
    for row in matrix:
        if not isinstance(row, list) or len(row) != first_len:
            return False
    return True


def combine_rows(
        matrix1: list[list[Element]],
        matrix2: list[list[Element]]) -> None:
    """
    Function accepts 2 matrices, `matrix1` and `matrix2`, and checks if
    they are valid and have the same number of rows. If yes, it
    concatenates each row of the second matrix onto the first one and
    updates `matrix1` in place. Otherwise, it does nothing.

    Mutates? YES

    >>> EMPTY = []
    >>> combine_rows(EMPTY, [])
    >>> EMPTY
    []
    >>> BINARY_3X3_COPY = deepcopy(BINARY_3X3)
    >>> combine_rows(BINARY_3X3_COPY, [[1], [1], [1]])
    >>> BINARY_3X3_COPY
    [[1, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 1]]
    >>> BINARY_3X3_COPY = deepcopy(BINARY_3X3)
    >>> combine_rows(BINARY_3X3_COPY, BINARY_3X4)
    >>> BINARY_3X3_COPY
    [[1, 1, 1, 0, 1, 1, 1], [1, 0, 0, 1, 0, 1, 1], [1, 1, 1, 1, 1, 0, 1]]
    """
    if not (is_valid_matrix(matrix1) and is_valid_matrix(matrix2)):
        return
    if len(matrix1) != len(matrix2):
        return
    for r in range(len(matrix1)):
        matrix1[r] = matrix1[r] + matrix2[r]


def invert_binary_values(matrix: list[list[int]]) -> None:
    """
    Flip 0 to 1 and 1 to 0 for every entry, in place.

    Mutates:
        matrix.
    """
    for row in matrix:
        for c in range(len(row)):
            row[c] = 1 - row[c]


def convert_binary_to_str(matrix: list[list[int]]) -> None:
    """
    Replace each 1 in `matrix` with a vowel and each 0 with a consonant,
    using `get_random_char`.

    If TESTING is True, mapping is deterministic (1→'a', 0→'b') so doctests
    don’t depend on randomness.

    Preconditions:
    `matrix` is rectangular.
     All elements are 0 or 1.

    Mutates:
        matrix (elements become str).
    """
    for row in matrix:
        for c in range(len(row)):
            row[c] = get_random_char(row[c])


def convert_str_to_binary(matrix: list[list[str]]) -> None:
    """Convert letters in `matrix` to binary.

    Vowels → VOWEL_VALUE (1), consonants → CONSONANT_VALUE (0).
    Non-letters default to CONSONANT_VALUE.

    Preconditions:
    `matrix` is rectangular and contains string characters.

    Mutates:
        matrix (elements become ints).
    """

    vowels = set(ALL_VOWELS)
    consonants = set(ALL_CONSONANTS)
    for row in matrix:
        for c in range(len(row)):
            ch = row[c]
            if ch in vowels:
                row[c] = VOWEL_VALUE
            elif ch in consonants:
                row[c] = CONSONANT_VALUE
            else:
                row[c] = CONSONANT_VALUE


def _shift_char(ch: str, key: int, encrypt: bool) -> str:
    """Return ch shifted within printable ASCII by key or -key.

    Args:
        ch: Single character to shift.
        key: Integer key (0..95 typically).
        encrypt: If True shift forward, else shift backward.

    Returns:
        Shifted character within ASCII_MIN..ASCII_MIN+ASCII_RANGE-1.
    """
    idx = (ord(ch) - ASCII_MIN) % ASCII_RANGE
    delta = key if encrypt else -key
    idx = (idx + delta) % ASCII_RANGE
    return chr(ASCII_MIN + idx)


def encrypt_or_decrypt(
        matrix: list[list[str]],
        key: int,
        encrypt: bool) -> None:
    """Shift every character by key (encrypt=True) or -key, in place.

    Precondition:
        matrix: Nested list of characters to mutate.
        key: Integer key.
        encrypt: True for encryption, False for decryption.

    Mutates:
        matrix.
    """
    for row in matrix:
        for c in range(len(row)):
            row[c] = _shift_char(row[c], key, encrypt)


def rotate_matrix(
        matrix: list[list[Element]]) -> list[list[Element]]:
    """Return a 90° clockwise rotation of matrix.

    Precondition:
        matrix: Rectangular nested list of int/str.

    Returns:
        A new rotated matrix. If invalid, returns matrix unchanged.
    """
    if not is_valid_matrix(matrix):
        return matrix
    if matrix == []:
        return []
    rows, cols = len(matrix), len(matrix[0])
    rotated = [[None for _ in range(rows)] for _ in range(cols)]
    for r in range(rows):
        for c in range(cols):
            rotated[c][rows - 1 - r] = matrix[r][c]
    return rotated


def flip_matrix(
        matrix: list[list[Element]],
        horizontal: bool) -> list[list[Element]]:
    """Return a flipped copy (horizontal if True, else vertical).

    Precondition:
        matrix: Rectangular nested list of int/str.
        horizontal: True to flip across horizontal axis (top↔bottom),
            False to flip across vertical axis (left↔right).

    Returns:
        A new flipped matrix. If invalid, returns matrix unchanged.
    """
    if not is_valid_matrix(matrix):
        return matrix
    if matrix == []:
        return []
    if horizontal:
        return [row[:] for row in matrix[::-1]]
    return [list(reversed(row)) for row in matrix]


def solve_mystery_phrase(
        encrypted_matrix: list[list[str]],
        target_hash: str,
        max_key_value: int) -> list[list[int]]:
    """"Return the decrypted binary matrix (list[list[int]])
    of encrypted_matrix that matches the given target_hash
    (this is done by checking check_secret_message(your_matrix, target_hash)),
    where the max_key_value is the maximum key value for the shift encryption.
    If no valid key produces the correct hash, return an empty list ([]).

    To decrypt the matrix, you will need to:
        Check all possible combinations of:
            - Key shifts from 0 to max_key_value
            - 0 to 3 rotations (4 rotations would give us
                the original matrix - 360 degrees)
            - No flip, horizontal flip, vertical flip or both.

        For each combination:
            - Convert the character matrix (str) into a binary matrix (int)
            - Call check_secret_message(your_matrix, target_hash)
                where your_matrix is the matrix produced after
                performing some combination of a key shift,
                rotation and/or flip.

    Please read the example provided in the Assignment handout.

    Precondition: matrix only contains string characters

    Mutates? NO

    Note it is recommended to use deepcopy in this function.
    For example:
        encrypted_matrix_copy = deepcopy(encrypted_matrix)

    >>> solve_mystery_phrase(A_ENCRYPTED, A_HASH, 20) == A_DECRYPTED
    True
    >>> solve_mystery_phrase(A_ENCRYPTED, 'not-a-hash', 20)
    []
    """
    for key in range(max_key_value + 1):
        dec = deepcopy(encrypted_matrix)
        encrypt_or_decrypt(dec, key, encrypt=False)
        bin_mat = deepcopy(dec)
        convert_str_to_binary(bin_mat)

        current = deepcopy(bin_mat)
        for _ in range(4):
            candidates = [
                current,
                flip_matrix(current, True),
                flip_matrix(current, False),
                flip_matrix(flip_matrix(current, True), False),
            ]
            for cand in candidates:
                if check_secret_message(cand, target_hash):
                    return cand
            current = rotate_matrix(current)
    return []


# =========================================================
# Helper functions

def get_random_char(character: int) -> str:
    """Return a random string given character, if
    the binary value is a binary integer, otherwise return character.
    If TESTING is True (which is true when running this file),
    then 1 is assigned as 'a' and everything else
    is assigned 'b' so we ensure that all docstring tests
    are do not depend on randomness.

    >>> get_random_char(0)
    'b'
    >>> get_random_char(1)
    'a'
    >>> get_random_char(2)
    2
    >>> get_random_char('a')
    'a'
    """

    if character not in [0, 1]:
        return character
    if character:
        if not TESTING:
            random_index = random.randint(0, len(ALL_VOWELS) - 1)
        else:
            random_index = 0
        return ALL_VOWELS[random_index]
    if not TESTING:
        random_index = random.randint(0, len(ALL_CONSONANTS) - 1)
    else:
        random_index = 0
    return ALL_CONSONANTS[random_index]


def check_secret_message(matrix: list[list[Element]],
                         target_hash: str) -> bool:
    """Return True if and only if the hash value of
    matrix matches target_hash

    >>> check_secret_message(A_ENCRYPTED, A_HASH)
    False
    >>> check_secret_message(A_DECRYPTED, A_HASH)
    True
    """

    matrix_str = str(matrix)
    return hashlib.sha256(matrix_str.encode()).hexdigest() == target_hash


# ==========================================================


if __name__ == "__main__":
    TESTING = True
    import doctest
    doctest.testmod()
