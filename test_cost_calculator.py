from cost_calculator import calculate_cost

# Test 1: Normal case
assert calculate_cost(500, 300, 2, 8) == 0.0034

# Test 2: Zero tokens
assert calculate_cost(0, 0, 2, 8) == 0

# Test 3: Negative input tokens
try:
    calculate_cost(-10, 300, 2, 8)
except ValueError:
    print("Test 3 passed: Negative tokens rejected")

# Test 4: Negative price
try:
    calculate_cost(500, 300, -2, 8)
except ValueError:
    print("Test 4 passed: Negative price rejected")

# Test 5: Invalid input type
try:
    calculate_cost("500", 300, 2, 8)
except TypeError:
    print("Test 5 passed: Invalid type rejected")

print("All tests completed!")

# Test 6: NaN
try:
    calculate_cost(float("nan"), 300, 2, 8)
except ValueError:
    print("Test 6 passed: NaN rejected")

# Test 7: Infinity
try:
    calculate_cost(500, float("inf"), 2, 8)
except ValueError:
    print("Test 7 passed: Infinity rejected")

# Test 8: Negative Infinity
try:
    calculate_cost(500, 300, 2, float("-inf"))
except ValueError:
    print("Test 8 passed: Negative Infinity rejected")

    # Test 9: Fractional tokens
try:
    calculate_cost(10.5, 300, 2, 8)
except TypeError:
    print("Test 9 passed: Fractional tokens rejected")


# Test 10: Boolean tokens
try:
    calculate_cost(True, 300, 2, 8)
except TypeError:
    print("Test 10 passed: Boolean tokens rejected")