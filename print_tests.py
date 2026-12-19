
from unittest_print import print_test, print_results
from functions import validate_expr
valid1 = "(a+20* (10 - c12) // 1000) ** 3 *-10"
valid2 = "(-abc)"
valid3 = " 10.25 //-3 "
invalid1_1 = "(a+20* (10 - c12) // 1000) ** 3 *- 10" #space after sign - 10
invalid1_2 = "(a+20* ((10 - c12) // 1000) ** 3 *- 10" #unbalanced parrenthesis ((10..
invalid1_3 = "((a+20* )(10 - c12) // 1000) ** 3 *-10" #closed ) before 10
invalid1_4 = "(a+20* (10 -- c12) // 1000) ** 3 *-10" # -- disallowed operator
invalid2_1 = "(-a bc)"# disallowed Python name
invalid3_1 = "10..25 //-3"#two dots in row
invalid3_2 = "10.25 0 //-3"#no operator between two numbers
print_test(f"{valid1}",\
            ("a+20*10-c12//1000**3*-10", ["a","20","10","c12",\
             "1000","3", "-10"], ["","+","*","-","//","**","*", ""]),\
                validate_expr(valid1))
print_test(f"{valid2}",("-abc",["-abc"],["", ""]),validate_expr(valid2) )
print_test(f"{valid3}", ("10.25//-3",["10.25","-3"],["","//",""]),validate_expr(valid3))
print_test(f"{invalid1_1}", None, validate_expr(invalid1_1))
print_test(f"{invalid1_2}", None, validate_expr(invalid1_2))
print_test(f"{invalid1_3}", None, validate_expr(invalid1_3))
print_test(f"{invalid1_4}", None, validate_expr(invalid1_4))
print_test(f"{invalid2_1}", None, validate_expr(invalid2_1))
print_test(f"{invalid3_1}", None, validate_expr(invalid3_1))
print_test(f"{invalid3_2}", None, validate_expr(invalid3_2))

valid4 = "((value_2))"
valid5 = "_total + 0.25"
valid6 = "8 // -2 ** 3 % 5"
valid7 = "1 - -2"
valid8 = " \t(-12.5)\n"
invalid4_1 = ""
invalid4_2 = " \t\n"
invalid4_3 = ".5"
invalid4_4 = "5."
invalid4_5 = "1e3"
invalid4_6 = "(a)(b)"
invalid4_7 = "(+a)"
invalid4_8 = "(a+)"
invalid4_9 = "a + 2)"
invalid4_10 = "a( + 2)"
invalid4_11 = "- 2"

print_test(f"{valid4}", ("value_2", ["value_2"], ["", ""]), validate_expr(valid4))
print_test(f"{valid5}", ("_total+0.25", ["_total", "0.25"], ["", "+", ""]), validate_expr(valid5))
print_test(f"{valid6}", ("8//-2**3%5", ["8", "-2", "3", "5"], ["", "//", "**", "%", ""]), validate_expr(valid6))
print_test(f"{valid7}", ("1--2", ["1", "-2"], ["", "-", ""]), validate_expr(valid7))
print_test(f"{valid8}", ("-12.5", ["-12.5"], ["", ""]), validate_expr(valid8))
print_test(f"{invalid4_1}", None, validate_expr(invalid4_1))
print_test(f"{invalid4_2}", None, validate_expr(invalid4_2))
print_test(f"{invalid4_3}", None, validate_expr(invalid4_3))
print_test(f"{invalid4_4}", None, validate_expr(invalid4_4))
print_test(f"{invalid4_5}", None, validate_expr(invalid4_5))
print_test(f"{invalid4_6}", None, validate_expr(invalid4_6))
print_test(f"{invalid4_7}", None, validate_expr(invalid4_7))
print_test(f"{invalid4_8}", None, validate_expr(invalid4_8))
print_test(f"{invalid4_9}", None, validate_expr(invalid4_9))
print_test(f"{invalid4_10}", None, validate_expr(invalid4_10))
print_test(f"{invalid4_11}", None, validate_expr(invalid4_11))

print_results()
