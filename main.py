import random, time
import tabulate

def ssort(L):
    ### selection sort
    if (len(L) == 1):
        return(L)
    else:
        m = L.index(min(L))
        print('selecting minimum %s' % L[m])       
        L[0], L[m] = L[m], L[0]
        print('recursively sorting L=%s\n' % L[1:])
        return [L[0]] + ssort(L[1:])
        
def qsort(a, pivot_fn):
    def qsort(pivot_fn, xs):
    n = len(xs)
    if n <= 1:
        return xs[:]
    i = pivot_fn(xs)
    lt, p, gt = _partition(xs, i)
    left_sorted = qsort(pivot_fn, lt)
    right_sorted = qsort(pivot_fn, gt)
    eq_count = len(xs) - len(lt) - len(gt)
    return left_sorted + [p] * eq_count + right_sorted

    
def time_search(sort_fn, mylist):
    import time
    start = time.perf_counter()
    _ = search_fn(mylist, key)
    end = time.perf_counter()
    return (end - start) * 1000.0
    ###

def compare_sort(sizes=[100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]):
    def compare_sort(sizes, list_gen, repeat=3, seed=42):
    import random
    random.seed(seed)
    rows = []
    for n in sizes:
        ssort_times = []
        q_first_times = []
        q_rand_times = []
        py_times = []
        for _ in range(repeat):
            arr = list_gen(n)
            ssort_times.append(time_fn(ssort, arr))
            q_first_times.append(time_fn(lambda a=arr: qsort(pivot_first, a), arr))
            q_rand_times.append(time_fn(lambda a=arr: qsort(pivot_random, a), arr))
            py_times.append(time_fn(sorted, arr))
        ssort_med = sorted(ssort_times)[repeat // 2]
        qfirst_med = sorted(q_first_times)[repeat // 2]
        qrand_med = sorted(q_rand_times)[repeat // 2]
        py_med = sorted(py_times)[repeat // 2]
        rows.append([n, ssort_med, qfirst_med, qrand_med, py_med])
    return rows

    ### TODO - sorting algorithms for comparison
    qsort_fixed_pivot = # 
    qsort_random_pivot = #
    tim_sort = #
    result = []
    for size in sizes:
        # create list in ascending order
        mylist = list(range(size))
        # shuffles list if needed
        #random.shuffle(mylist)
        result.append([
            len(mylist),
            time_search(qsort_fixed_pivot, mylist),
            time_search(qsort_random_pivot, mylist),
        ])
    return result
    ###

def print_results(results):
    def print_results(rows, title="Results"):
    from tabulate import tabulate
    headers = ["n", "ssort (ms)", "qsort-first (ms)", "qsort-rand (ms)", "timsort (ms)"]
    print(f"\n{title}")
    print(tabulate(rows, headers=headers, floatfmt=".3f", tablefmt="github"))

    print(tabulate.tabulate(results,
                            headers=['n', 'qsort-fixed-pivot', 'qsort-random-pivot'],
                            floatfmt=".3f",
                            tablefmt="github"))

def test_print():
    print_results(compare_sort())

random.seed()
test_print()
