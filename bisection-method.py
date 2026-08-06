
def square_root_bisection(sq_target, tolerance=1e-7, max_num=100):
    if sq_target <0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    
    if sq_target == 0 or sq_target==1:
        print(f"The square root of {sq_target} is {sq_target}")
        return sq_target

    low = 0
    high = max(1, sq_target)

    for _ in range(max_num):
        root = (low + high) / 2
        if abs(root**2 -sq_target)<= tolerance:
            print(f"The square root of {sq_target} is approximately {root}")
            return root
        if root**2 < sq_target:
            low = root
        else:
            high=root
    
    print(f"Failed to converge within {max_num} iterations")
    return None