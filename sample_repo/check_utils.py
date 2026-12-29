# Runs on both Python 2 and 3, so it is never converted
from __future__ import print_function
from utils import average, clean_name

print(average([1, 2]))
print(average([]))
print(clean_name("  jOHN smith "))
