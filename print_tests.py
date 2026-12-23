
from unittest_print import print_test, print_results
from functions import get_breaking_point, access_point
"""
think how to test the get_breaking_point function with no direct access
 the __breaking_point global variable
"""

def _test_get_breaking_point():
    found_breaking_point = get_breaking_point()

    is_current_more_or_equal = False
    is_previous_less = False

    try:
        access_point(found_breaking_point)
    except ValueError:
        is_current_more_or_equal = True

    if is_current_more_or_equal:
        try:
            access_point(found_breaking_point - 1)
        except ValueError:
            pass
        else:
            is_previous_less = True

    return is_current_more_or_equal and is_previous_less

for i in range(1, 51):
    print_test(f"Testing get_breaking_point {i}/50", True, _test_get_breaking_point())

if __name__ == 'main':
    print_results()