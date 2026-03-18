
import sys
import os

# Add current directory to path so we can import submission_template
sys.path.append(os.getcwd())

try:
    from submission_template import Deutsch
    
    print("Initializing Deutsch class...")
    d = Deutsch()
    
    print("Running Deutsch algorithm...")
    results = d.run()
    
    print("\nResults:")
    for func_name, result in results.items():
        print(f"{func_name}: {result}")
        
    # Verification
    expected = {
        "constant_0_function": "Constant Function",
        "constant_1_function": "Constant Function",
        "identity_function": "Balanced Function",
        "not_function": "Balanced Function"
    }
    
    all_passed = True
    for func_name, expected_result in expected.items():
        if results.get(func_name) != expected_result:
            print(f"FAILED: {func_name} - Expected {expected_result}, got {results.get(func_name)}")
            all_passed = False
    
    if all_passed:
        print("\nAll tests passed!")
        sys.exit(0)
    else:
        print("\nSome tests failed.")
        sys.exit(1)

except Exception as e:
    print(f"\nAn error occurred: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
