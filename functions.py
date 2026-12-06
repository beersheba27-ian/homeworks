from itertools import batched
from math import ceil

_GROUP_MARKER = "xxx"


def cipher_text(plain_text: str, key: str) -> list[str]:
    """
    'plain_text' - being ciphered text containing only printable ASCII symbols
    'key' - string containing non-repeated printable ASCII symbols
      as unique symbols for converting from number to string and vice versa
      for example for standard decimal conversions it's '0123456789'but
      for ciphering they will be the different, for example '.-" implies binary conversions
       with two symbols '.' and '-'.
    returns list of ciphered parts of the initial text
    Two steps ciphering algorithm:
    - Text is splitted on groups. Each group, possibly except the last one,
    contains part of the initial text with 5% symbols from the text length
    - Each part is converted from a string presentation to an integer number,
      according to 95-th numeral system (all printable ASCII symbols from space 
      to ~)
    - Each number of a converted part is converted to appropriate string according 
    to symbols of 'key'
    - list of such strings is returned (So far we cannot get from the list string as cipher text)  
    """
    result = []
    if plain_text:
        groups = _split_text_into_groups(plain_text)
        prepared_groups = _preserve_leading_spaces(groups, _GROUP_MARKER)

        for group in prepared_groups:
            number = _text_group_to_base95_number(group)
            result.append(_number_to_key_text(number, key))

    return result


def decipher_list_text(list_text: list[str], key: str) -> str:
    """
    'list_text' - list of the strings presenting ciphered text from 'cipher_text'
    function
    'key' - string containing unique printable ASCII symbols (should equal the key from ciphering)
    Three steps algorithm:
    - convert list_text to list of the numbers in accordance to the 'key'
    - convert list of the numbers to list of the strings by 95-th numeral system 
    - get plain text by joining list of the strings and return it
    """ 
    result = ""
    if list_text:
        decoded_groups = []
        for ciphered_group in list_text:
            number = _key_text_to_number(ciphered_group, key)
            decoded_groups.append(_base95_number_to_text_group(number))

        result = _restore_groups_and_remove_marker(decoded_groups, _GROUP_MARKER)

    return result


def _split_text_into_groups(plain_text: str) -> list[str]:
    """Split text according to the task's group-size rule."""
    count = ceil(len(plain_text) * 0.05)
    return ["".join(x) for x in batched(plain_text, count)]


def _preserve_leading_spaces(groups: list[str], marker: str) -> list[str]:
    """Move group-leading spaces left and attach a marker to the first group."""
    result = groups.copy()
    result[0] = marker + result[0]

    size = len(result)
    for i in range(1, size):
        if result[i].startswith(" "):
            space_count = len(result[i]) - len(result[i].lstrip(" "))
            spaces = " " * space_count
            result[i] = result[i][space_count:]
            previous_index = i - 1
            while previous_index > 0 and not result[previous_index]:
                previous_index -= 1
            result[previous_index] += spaces
    return result


def _text_group_to_base95_number(group: str) -> int:
    """Convert a printable-ASCII group into one base-95 value."""
    result = 0
    size = len(group)
    position = 0

    for i in range(size-1, -1, -1):
        code = (ord(group[i]) - 32) * (95**position)
        result += code
        position += 1

    return result


def _number_to_key_text(number: int, key: str) -> str:
    """Represent a non-negative number using the digits supplied by key."""
    result = ""
    baseX = len(key)
    while number > 0:
        number, digit = divmod(number, baseX)
        result += key[digit]
    return result[::-1]


def _key_text_to_number(key_text: str, key: str) -> int:
    """Convert a key-digit string into its non-negative integer value."""
    result = 0
    baseX = len(key)

    for symbol in key_text:
        result = result * baseX + key.index(symbol)

    return result


def _base95_number_to_text_group(number: int) -> str:
    """Convert a base-95 value back into its printable-ASCII group."""
    result = ""
    while number > 0:
        number, digit = divmod(number, 95)
        result += chr(digit + 32)
    return result[::-1]


def _restore_groups_and_remove_marker(groups: list[str], marker: str) -> str:
    """Remove the injected first-group marker and concatenate the text groups."""
    groups[0] = groups[0].replace("xxx", "", count=1)
    return "".join(groups)
