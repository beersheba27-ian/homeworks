from functions import (
    get_counts_strings,
    get_occurrences_counts,
    minMaxAvg,
    update_with_first_removing,
)
from unittest_print import print_results, print_test


# minMaxAvg
print_test("minMaxAvg: empty list", {}, minMaxAvg([]))
print_test("minMaxAvg: single positive value", {"min": 7, "max": 7, "avg": 7}, minMaxAvg([7]))
print_test("minMaxAvg: single negative value", {"min": -5, "max": -5, "avg": -5}, minMaxAvg([-5]))
print_test("minMaxAvg: single zero", {"min": 0, "max": 0, "avg": 0}, minMaxAvg([0]))
print_test(
    "minMaxAvg: positive range",
    {"min": 2, "max": 9, "avg": 5},
    minMaxAvg([4, 9, 2, 6]),
)
print_test(
    "minMaxAvg: negative range",
    {"min": -20, "max": -2, "avg": -10},
    minMaxAvg([-20, -9, -2, -9]),
)
print_test(
    "minMaxAvg: mixed signs",
    {"min": -10, "max": 10, "avg": 0},
    minMaxAvg([-10, 10]),
)
print_test(
    "minMaxAvg: rounded average",
    {"min": 1, "max": 2, "avg": 2},
    minMaxAvg([1, 2]),
)
print_test(
    "minMaxAvg: all equal values",
    {"min": 3, "max": 3, "avg": 3},
    minMaxAvg([3, 3, 3, 3]),
)
print_test(
    "minMaxAvg: zero and negatives",
    {"min": -7, "max": 0, "avg": -3},
    minMaxAvg([-7, 0, -2]),
)


# get_occurrences_counts
print_test("get_occurrences_counts: empty list", [], get_occurrences_counts([]))
print_test(
    "get_occurrences_counts: repeated and unique values",
    ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"],
    get_occurrences_counts(["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]),
)
print_test(
    "get_occurrences_counts: one repeated value",
    ["x=>4"],
    get_occurrences_counts(["x", "x", "x", "x"]),
)
print_test(
    "get_occurrences_counts: all unique values",
    ["alpha=>1", "beta=>1", "gamma=>1"],
    get_occurrences_counts(["gamma", "alpha", "beta"]),
)
print_test(
    "get_occurrences_counts: equal counts are alphabetized",
    ["a=>2", "b=>2", "aa=>1", "c=>1"],
    get_occurrences_counts(["c", "b", "a", "aa", "b", "a"]),
)
print_test(
    "get_occurrences_counts: case-sensitive strings",
    ["A=>2", "a=>1", "aB=>1"],
    get_occurrences_counts(["a", "A", "aB", "A"]),
)


# get_counts_strings
print_test("get_counts_strings: empty list", {}, get_counts_strings([]))
print_test(
    "get_counts_strings: repeated and unique values",
    {3: ["lmn"], 2: ["y"], 1: ["a", "ab", "vs"]},
    get_counts_strings(["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]),
)
print_test(
    "get_counts_strings: all unique values",
    {1: ["alpha", "beta", "gamma"]},
    get_counts_strings(["gamma", "alpha", "beta"]),
)
print_test(
    "get_counts_strings: one repeated value",
    {4: ["x"]},
    get_counts_strings(["x", "x", "x", "x"]),
)
print_test(
    "get_counts_strings: equal counts in sorted lists",
    {2: ["a", "b"], 1: ["aa", "c"]},
    get_counts_strings(["c", "b", "a", "aa", "b", "a"]),
)
print_test(
    "get_counts_strings: case-sensitive strings",
    {2: ["A"], 1: ["a", "aB"]},
    get_counts_strings(["a", "A", "aB", "A"]),
)


# update_with_first_removing
cache = {"a": 10, "b": 20, "c": 30}
result = update_with_first_removing(cache, ("a", 40), 3)
print_test("update_with_first_removing: existing key updates value", {"a": 40, "b": 20, "c": 30}, cache)
print_test("update_with_first_removing: existing key returns None", None, result)

cache = {"a": 10, "b": 20, "c": 30}
result = update_with_first_removing(cache, ("d", 40), 3)
print_test("update_with_first_removing: add at limit removes first", {"b": 20, "c": 30, "d": 40}, cache)
print_test("update_with_first_removing: add at limit returns None", None, result)

cache = {}
update_with_first_removing(cache, ("only", 1), 1)
print_test("update_with_first_removing: empty cache", {"only": 1}, cache)

cache = {"first": 1}
update_with_first_removing(cache, ("second", 2), 3)
print_test("update_with_first_removing: below limit", {"first": 1, "second": 2}, cache)

cache = {"only": 1}
update_with_first_removing(cache, ("only", 99), 1)
print_test("update_with_first_removing: update in one-item cache", {"only": 99}, cache)

cache = {"a": 1}
update_with_first_removing(cache, ("b", 2), 1)
print_test("update_with_first_removing: limit of one", {"b": 2}, cache)

cache = {"a": None, "b": 0}
update_with_first_removing(cache, ("a", 7), 2)
print_test("update_with_first_removing: falsey and None values", {"a": 7, "b": 0}, cache)

cache = {"a": 1, "b": 2}
update_with_first_removing(cache, ("a", 3), 0)
print_test("update_with_first_removing: existing key with zero limit", {"a": 3, "b": 2}, cache)

cache = {}
update_with_first_removing(cache, ("new", 5), 0)
print_test("update_with_first_removing: adding to zero limit", {}, cache)


if __name__ == "__main__":
    print_results()