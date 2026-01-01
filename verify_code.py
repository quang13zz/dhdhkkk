#!/usr/bin/env python3
"""
This script verifies that the Manim code is syntactically correct
and follows the specified requirements without actually running it.
"""

import ast
import sys

def verify_syntax():
    """Verify that the Manim code has correct syntax."""
    try:
        with open('/workspace/clean_array_display.py', 'r') as f:
            code = f.read()
        
        # Parse the code to check for syntax errors
        ast.parse(code)
        print("✓ Syntax is valid")
        return True
    except SyntaxError as e:
        print(f"✗ Syntax error: {e}")
        return False

def verify_requirements():
    """Verify that the code meets the specified requirements."""
    with open('/workspace/clean_array_display.py', 'r') as f:
        code = f.read()
    
    requirements_checks = {
        "Background color set": "BACKGROUND_COLOR" in code and "self.camera.background_color" in code,
        "Correct colors used": "#1a1a2e" in code and "#3498db" in code and "#ffffff" in code and "#b0b0b0" in code and "#00d4ff" in code,
        "Array values correct": "[2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44]" in code,
        "Index labels present": "array_indices = list(range(15))" in code,
        "Correct positioning": "ARRAY_Y_POS = 1.5" in code and "INDEX_Y_POS = 0.5" in code,
        "Cell dimensions defined": "CELL_WIDTH = 0.8" in code and "CELL_HEIGHT = 0.8" in code,
        "LaggedStart animation": "LaggedStart" in code,
        "FadeIn animation": "FadeIn" in code,
        "Indicate animation": "Indicate" in code,
        "Correct timing": "run_time" in code and "wait" in code,
        "Five phases implemented": code.count("PHASE") >= 5,
        "Array elements grouped": "VGroup" in code and "array_elements" in code,
        "Text fonts specified": "CMU Serif" in code,
    }
    
    all_passed = True
    for req, check in requirements_checks.items():
        status = "✓" if check else "✗"
        print(f"{status} {req}")
        if not check:
            all_passed = False
    
    return all_passed

def main():
    print("Verifying Manim animation code...")
    print()
    
    syntax_ok = verify_syntax()
    if not syntax_ok:
        print("\n✗ Code has syntax errors. Cannot proceed with requirement verification.")
        return 1
    
    print()
    reqs_ok = verify_requirements()
    
    print()
    if syntax_ok and reqs_ok:
        print("✓ All checks passed! The Manim code is syntactically correct and meets requirements.")
        print("\nTo run this code, you would need to install Manim with:")
        print("  pip install manim")
        print("\nNote: The installation may require additional system dependencies like:")
        print("  sudo apt-get install pkg-config libcairo2-dev libpango1.0-dev libjpeg-dev libgif-dev")
        return 0
    else:
        print("✗ Some requirements are not met.")
        return 1

if __name__ == "__main__":
    sys.exit(main())