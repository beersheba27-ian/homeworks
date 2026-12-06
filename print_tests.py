from unittest_print import print_results, print_test
from functions import cipher_text, decipher_list_text
key = "lmn1$*/a9^%()"
text = "Python is a popular programming language known for clear, readable code.\
Programs combine instructions, functions,and reusable modules.\
 The standard library offers many features,and community packages add much more.\
 Good code uses clear names,small functions with only one return statement, and tests. "
cipher: list[str] = cipher_text(text, key)
def __get_result_test(is_not_implemented:bool)->bool|str:
    return 'not implemented' if is_not_implemented else decipher_list_text(cipher, key)==text
print_test(f"ciphering text  {text}", True, __get_result_test(True))
print_results()

