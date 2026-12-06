def cipher_text(plain_text: str, key:str)->list[str]:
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
    return []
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
    return "" 