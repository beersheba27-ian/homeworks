from functions import *
from unittest_print import *


PRINTABLE_ASCII = "".join(chr(code) for code in range(32, 127))


# cipher_shift: ordinary, empty, and unchanged input
print_test("cipher_shift: empty text", "", cipher_shift("", 7))
print_test("cipher_shift: zero shift", "Hello, World!", cipher_shift("Hello, World!", 0))
print_test("cipher_shift: positive shift", "Khoor/#Zruog$", cipher_shift("Hello, World!", 3))
print_test("cipher_shift: negative shift", "Ebiil)|Tloia}", cipher_shift("Hello, World!", -3))
print_test("cipher_shift: spaces and punctuation", "\"#$", cipher_shift(" !\"", 2))
print_test("cipher_shift: repeated characters", "bbb", cipher_shift("aaa", 1))

# cipher_shift: printable ASCII boundaries and wrap-around
print_test("cipher_shift: space shifts forward", "!", cipher_shift(" ", 1))
print_test("cipher_shift: tilde wraps to space", " ", cipher_shift("~", 1))
print_test("cipher_shift: space wraps backward to tilde", "~", cipher_shift(" ", -1))
print_test("cipher_shift: tilde shifts backward", "}", cipher_shift("~", -1))
print_test("cipher_shift: shift by full alphabet", "A z~", cipher_shift("A z~", 95))
print_test("cipher_shift: multiple full rotations", "A z~", cipher_shift("A z~", 190))
print_test("cipher_shift: one past full rotation", "B!{ ", cipher_shift("A z~", 96))
print_test("cipher_shift: negative full rotation", "A z~", cipher_shift("A z~", -95))
print_test("cipher_shift: negative one past full rotation", "@~y}", cipher_shift("A z~", -96))
print_test(
    "cipher_shift: rotate every printable ASCII character",
    PRINTABLE_ASCII[1:] + PRINTABLE_ASCII[:1],
    cipher_shift(PRINTABLE_ASCII, 1),
)

# decipher_shift: ordinary, empty, and unchanged input
print_test("decipher_shift: empty text", "", decipher_shift("", -12))
print_test(
    "decipher_shift: zero shift",
    "Khoor/#Zruog$",
    decipher_shift("Khoor/#Zruog$", 0),
)
print_test(
    "decipher_shift: positive shift is subtracted",
    "Hello, World!",
    decipher_shift("Khoor/#Zruog$", 3),
)
print_test(
    "decipher_shift: negative shift is added",
    "Hello, World!",
    decipher_shift(    "Ebiil)|Tloia}", -3),
)

# decipher_shift: printable ASCII boundaries and wrap-around
print_test("decipher_shift: space wraps backward to tilde", "~", decipher_shift(" ", 1))
print_test("decipher_shift: tilde shifts backward", "}", decipher_shift("~", 1))
print_test("decipher_shift: tilde wraps forward to space", " ", decipher_shift("~", -1))
print_test("decipher_shift: space shifts forward", "!", decipher_shift(" ", -1))
print_test("decipher_shift: subtract full alphabet", "A z~", decipher_shift("A z~", 95))
print_test("decipher_shift: subtract multiple rotations", "A z~", decipher_shift("A z~", 190))
print_test("decipher_shift: subtract one past full rotation", "@~y}", decipher_shift("A z~", 96))
print_test("decipher_shift: negative full rotation", "A z~", decipher_shift("A z~", -95))
print_test("decipher_shift: negative one past full rotation", "B!{ ", decipher_shift("A z~", -96))
print_test(
    "decipher_shift: rotate every printable ASCII character",
    PRINTABLE_ASCII[-1] + PRINTABLE_ASCII[:-1],
    decipher_shift(PRINTABLE_ASCII, 1),
)

# Ciphering and deciphering should reverse one another, including wrap-around.
text = " ~Az09!@#$%^&*()"
for shift in (0, 1, -1, 94, 95, 96, -94, -95, -96, 190, -190):
    encrypted = cipher_shift(text, shift)
    print_test(
        f"cipher_shift and decipher_shift are inverses for shift {shift}",
        text,
        decipher_shift(encrypted, shift),
    )


if __name__ == "__main__":
    print_results()