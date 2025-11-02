"""
Test script for calculator agent
Tests the calculator functions without requiring OpenAI API
"""

from calculator_agent import add, subtract, multiply, divide, power

def test_calculator_functions():
    """Test all calculator functions"""
    print("Testing Calculator Functions")
    print("=" * 50)

    # Test add
    result = add(25, 17)
    print(f"✓ add(25, 17) = {result}")
    assert result == 42, f"Expected 42, got {result}"

    # Test subtract
    result = subtract(50, 8)
    print(f"✓ subtract(50, 8) = {result}")
    assert result == 42, f"Expected 42, got {result}"

    # Test multiply
    result = multiply(6, 7)
    print(f"✓ multiply(6, 7) = {result}")
    assert result == 42, f"Expected 42, got {result}"

    # Test divide
    result = divide(144, 12)
    print(f"✓ divide(144, 12) = {result}")
    assert result == 12, f"Expected 12, got {result}"

    # Test power
    result = power(5, 3)
    print(f"✓ power(5, 3) = {result}")
    assert result == 125, f"Expected 125, got {result}"

    # Test divide by zero
    try:
        divide(10, 0)
        print("✗ divide by zero should raise ValueError")
        assert False
    except ValueError as e:
        print(f"✓ divide(10, 0) raises ValueError: {e}")

    print("=" * 50)
    print("All calculator functions work correctly!")
    print("\nTo test the full agent with OpenAI:")
    print("1. Set your OpenAI API key:")
    print("   export OPENAI_API_KEY='your-api-key-here'")
    print("2. Run: ./start")

if __name__ == "__main__":
    test_calculator_functions()
