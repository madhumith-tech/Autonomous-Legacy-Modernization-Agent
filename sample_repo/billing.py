# Python 2 billing code
from utils import average, clean_name


def parse_amount(text):
    try:
        return int(text)
    except ValueError, error:
        print "Bad amount:", error
        return 0


def total_by_customer(orders):
    totals = {}
    for name, amount in orders:
        key = clean_name(name)
        totals[key] = totals.get(key, 0) + amount
    return totals


def print_report(orders):
    totals = total_by_customer(orders)
    for name, total in sorted(totals.iteritems()):
        print "%s: %d" % (name, total)
    print "Average order:", average([amount for name, amount in orders])
