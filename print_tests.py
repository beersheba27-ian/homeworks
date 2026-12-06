from functions import cipher_text, decipher_list_text
from unittest_print import print_results, print_test


# Using all printable ASCII symbols as the key makes each base-95 digit map
# back to the same printable character, so expected groups are easy to read.
ASCII_KEY = "".join(chr(code) for code in range(32, 127))


# Tests for cipher_text
print_test("cipher_text: empty text", [], cipher_text("", ASCII_KEY))
print_test("cipher_text: one character", ["xxxA"], cipher_text("A", ASCII_KEY))
print_test(
    "cipher_text: binary key",
    ["-..-...-.---......---..-..-"],
    cipher_text("A", ".-"),
)
print_test("cipher_text: initial space is preserved", ["xxx ", "A"], cipher_text(" A", ASCII_KEY))
print_test(
    "cipher_text: text split into single-character groups",
    ["xxxa", "b", "c"],
    cipher_text("abc", ASCII_KEY),
)
print_test(
    "cipher_text: text split into two-character groups",
    ["xxxab", "cd", "ef", "gh", "ij", "kl", "mn", "op", "qr", "st", "u"],
    cipher_text("abcdefghijklmnopqrstu", ASCII_KEY),
)
print_test(
    "cipher_text: leading space at a group boundary moves to previous group",
    ["xxxab ", "c", "dd", "dd", "dd", "dd", "dd", "dd", "dd", "dd", "d"],
    cipher_text("ab c" + "d" * 17, ASCII_KEY),
)
print_test(
    "cipher_text: trailing space is retained",
    ["xxxaa", "aa", "aa", "aa", "aa", "aa", "aa", "aa", "aa", "aa", "B "],
    cipher_text("a" * 20 + "B ", ASCII_KEY),
)
print_test(
    "cipher_text: printable ASCII boundaries",
    ["xxx ", "~"],
    cipher_text(" ~", ASCII_KEY),
)
print_test(
    "cipher_text: source contains the marker text",
    ["xxxx", "x", "x", "A"],
    cipher_text("xxxA", ASCII_KEY),
)
print_test(
    "cipher_text: decimal key",
    ["76251593"],
    cipher_text("A", "0123456789"),
)
print_test(
    "cipher_text: ternary key",
    ["bcaccbbacccbbcaac"],
    cipher_text("A", "abc"),
)
print_test(
    "cipher_text: different printable key symbols",
    ["-..-...-.---......--.-.-...", "-", "-.----."],
    cipher_text(" !~", ".-"),
)
print_test(
    "cipher_text: several groups with decimal key",
    ["76251600", "73", "1"],
    cipher_text("Hi!", "0123456789"),
)


# Tests for decipher_list_text. With ASCII_KEY, these list items represent
# their decoded base-95 groups directly.
print_test("decipher_list_text: empty list", "", decipher_list_text([], ASCII_KEY))
print_test("decipher_list_text: marker-only group", "", decipher_list_text(["xxx"], ASCII_KEY))
print_test("decipher_list_text: one group", "Hello", decipher_list_text(["xxxHello"], ASCII_KEY))
print_test(
    "decipher_list_text: binary key",
    "A",
    decipher_list_text(["-..-...-.---......---..-..-"], ".-"),
)
print_test(
    "decipher_list_text: decimal key",
    "A",
    decipher_list_text(["76251593"], "0123456789"),
)
print_test(
    "decipher_list_text: ternary key",
    "A",
    decipher_list_text(["bcaccbbacccbbcaac"], "abc"),
)
print_test(
    "decipher_list_text: multiple groups with a non-ASCII key",
    "Hi!",
    decipher_list_text(["76251600", "73", "1"], "0123456789"),
)
print_test(
    "decipher_list_text: printable ASCII boundary characters",
    " ~",
    decipher_list_text(["xxx ", "~"], ASCII_KEY),
)
print_test(
    "decipher_list_text: concatenate multiple groups",
    "abcdefgh",
    decipher_list_text(["xxxabc", "de", "fgh"], ASCII_KEY),
)
print_test(
    "decipher_list_text: retain leading spaces stored after marker",
    "  A",
    decipher_list_text(["xxx  ", "A"], ASCII_KEY),
)
print_test(
    "decipher_list_text: retain trailing spaces",
    "ABC  ",
    decipher_list_text(["xxxAB", "C  "], ASCII_KEY),
)
print_test(
    "decipher_list_text: marker-like text in content is retained",
    "xxxA",
    decipher_list_text(["xxxxxxA"], ASCII_KEY),
)
print_test(
    "decipher_list_text: repeated trailing spaces",
    "A   ",
    decipher_list_text(["xxxA   "], ASCII_KEY),
)
print_test(
    "decipher_list_text: multiple initial spaces",
    "   A",
    decipher_list_text(["xxx   ", "A"], ASCII_KEY),
)

# End-to-end tests across key bases and whitespace edge cases.
for round_trip_text, round_trip_key in (
    ("", ".-"),
    ("a  b", ".-"),
    ("   ", "abc"),
    (" A  B ", "0123456789"),
    ("xxxA", "lmn1$*/a9^%()"),
    (ASCII_KEY, "abc"),
):
    encrypted_text = cipher_text(round_trip_text, round_trip_key)
    print_test(
        f"cipher/decipher round trip with key {round_trip_key!r}",
        round_trip_text,
        decipher_list_text(encrypted_text, round_trip_key),
    )

# Longer end-to-end test with a non-standard key.
key = "lmn1$*/a9^%()"
text = "Python is a popular programming language known for clear, readable code.\
Programs combine instructions, functions,and reusable modules.\
The standard library offers many features,and community packages add much more.\
Good code uses clear names,small functions with only one return statement, and tests. "
cipher: list[str] = cipher_text(text, key)
print_test(
    "cipher/decipher round trip: long text",
    text,
    decipher_list_text(cipher, key),
)

if __name__ == "__main__":
    print_results()
