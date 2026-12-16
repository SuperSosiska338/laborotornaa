from calc.sorting import *
from calc.arrays import *
import time


data = fill_full(5000)


def sorting(func):
    datac = data.copy()
    start = time.perf_counter()
    func(datac)
    elapsed_time = time.perf_counter() - start
    print(datac[-5:])
    print(func,elapsed_time)

sorting(heap)
sorting(merge)
sorting(quick)
sorting(counting)
sorting(insertion)
sorting(selection)
#sorting(bubble)

