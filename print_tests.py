
from unittest_print import print_test, print_results
from functions import get_breaking_point, access_point
"""
think how to test the get_breaking_point function with no direct access
 the __breaking_point global variable
"""
def was_exception(bp: int)->bool:
    fl_exception = False
    try:
      access_point(bp)
    except Exception:
       fl_exception = True
    return fl_exception     
bp = get_breaking_point()
print_test(f"for breaking point {bp} there should be Exception", True,
            was_exception(bp))
print_test(f"For one point ({bp - 1}) before breaking point {bp} \
there shouldn't be exception", False, was_exception(bp - 1))
print_results()


