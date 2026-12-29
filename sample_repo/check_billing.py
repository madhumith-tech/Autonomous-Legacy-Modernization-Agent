# Runs on both Python 2 and 3, so it is never converted
from __future__ import print_function
from billing import parse_amount, print_report

print(parse_amount("42"))
print(parse_amount("abc"))
print_report([(" alice ", 100), ("BOB", 55), ("alice", 20)])
