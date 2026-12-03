from giao_dich_lon import largest
def run_tests():
    assert largest([]) is None

    assert largest([75000]) == 75000

    assert largest([10000, 20000, 30000]) == 30000

    assert largest([40000, 90000, 90000, 50000]) == 90000

    june = [150000, 2500000, 49000, 1000000, 320000]
    original = june.copy()
    assert largest(june) == 2500000
    assert june == original

    print("All 5 checks passed.")



