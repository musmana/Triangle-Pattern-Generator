def right_triangle(height):
    """Generate a right-angled triangle"""
    print("\nRight-Angled Triangle:")
    for i in range(1, height + 1):
        print('*' * i)

def inverted_right_triangle(height):
    """Generate an inverted right-angled triangle"""
    print("\nInverted Right-Angled Triangle:")
    for i in range(height, 0, -1):
        print('*' * i)

def centered_triangle(height):
    """Generate a centered triangle"""
    print("\nCentered Triangle:")
    for i in range(1, height + 1):
        spaces = ' ' * (height - i)
        stars = '*' * (2 * i - 1)
        print(spaces + stars)

def inverted_centered_triangle(height):
    """Generate an inverted centered triangle"""
    print("\nInverted Centered Triangle:")
    for i in range(height, 0, -1):
        spaces = ' ' * (height - i)
        stars = '*' * (2 * i - 1)
        print(spaces + stars)

def number_triangle(height):
    """Generate a triangle with numbers"""
    print("\nNumber Triangle:")
    for i in range(1, height + 1):
        for j in range(1, i + 1):
            print(j, end=' ')
        print()

def pyramid_triangle(height):
    """Generate a pyramid with numbers"""
    print("\nPyramid Number Triangle:")
    for i in range(1, height + 1):
        # Print leading spaces
        print(' ' * (height - i), end='')
        
        # Print numbers in ascending order
        for j in range(1, i + 1):
            print(j, end='')
        
        # Print numbers in descending order (excluding the first number)
        for j in range(i - 1, 0, -1):
            print(j, end='')
        
        print()

def alphabet_triangle(height):
    """Generate a triangle with alphabets"""
    print("\nAlphabet Triangle:")
    for i in range(1, height + 1):
        for j in range(i):
            print(chr(65 + j), end=' ')
        print()

def hollow_triangle(height):
    """Generate a hollow triangle"""
    print("\nHollow Triangle:")
    for i in range(1, height + 1):
        if i == 1:
            # First row: single star
            print(' ' * (height - i) + '*')
        elif i == height:
            # Last row: full line of stars
            print('* ' * height)
        else:
            # Middle rows: stars at edges, spaces in between
            spaces = ' ' * (2 * i - 3)
            print(' ' * (height - i) + '*' + spaces + '*')

def diamond_pattern(height):
    """Generate a diamond pattern"""
    print("\nDiamond Pattern:")
    # Upper half
    for i in range(1, height + 1):
        spaces = ' ' * (height - i)
        stars = '*' * (2 * i - 1)
        print(spaces + stars)
    
    # Lower half
    for i in range(height - 1, 0, -1):
        spaces = ' ' * (height - i)
        stars = '*' * (2 * i - 1)
        print(spaces + stars)

def fibonacci_triangle(height):
    """Generate a triangle with Fibonacci numbers"""
    print("\nFibonacci Triangle:")
    a, b = 0, 1
    for i in range(1, height + 1):
        for j in range(i):
            print(a, end=' ')
            a, b = b, a + b
        print()

def custom_character_triangle(height, char):
    """Generate triangle with custom character"""
    print(f"\nCustom Character Triangle ({char}):")
    for i in range(1, height + 1):
        print(char * i)

def display_all_patterns(height):
    """Display all triangle patterns"""
    print(f"\n{'='*50}")
    print(f"ALL TRIANGLE PATTERNS (Height: {height})")
    print(f"{'='*50}")
    
    right_triangle(height)
    inverted_right_triangle(height)
    centered_triangle(height)
    inverted_centered_triangle(height)
    number_triangle(height)
    pyramid_triangle(height)
    alphabet_triangle(height)
    hollow_triangle(height)
    
    # Diamond needs smaller height to fit well
    diamond_height = min(height, 5)
    if diamond_height >= 2:
        diamond_pattern(diamond_height)
    
    # Fibonacci triangle with limited height
    fib_height = min(height, 4)
    fibonacci_triangle(fib_height)
    
    custom_character_triangle(height, '$')

def pattern_generator():
    """Main pattern generator function"""
    print("=== Triangle Pattern Generator ===")
    
    while True:
        try:
            height = int(input("\nEnter the height of triangles (3-8 recommended): "))
            
            if height <= 0:
                print("Please enter a positive number!")
                continue
            elif height > 15:
                print("Warning: Large heights may not display well!")
                choice = input("Continue anyway? (y/n): ").lower()
                if choice != 'y':
                    continue
            
            print("\nChoose an option:")
            print("1. Right-Angled Triangle")
            print("2. Inverted Right Triangle")
            print("3. Centered Triangle")
            print("4. Inverted Centered Triangle")
            print("5. Number Triangle")
            print("6. Pyramid Number Triangle")
            print("7. Alphabet Triangle")
            print("8. Hollow Triangle")
            print("9. Diamond Pattern")
            print("10. Fibonacci Triangle")
            print("11. Custom Character Triangle")
            print("12. Show All Patterns")
            print("13. Exit")
            
            choice = input("Enter your choice (1-13): ").strip()
            
            if choice == '1':
                right_triangle(height)
            elif choice == '2':
                inverted_right_triangle(height)
            elif choice == '3':
                centered_triangle(height)
            elif choice == '4':
                inverted_centered_triangle(height)
            elif choice == '5':
                number_triangle(height)
            elif choice == '6':
                pyramid_triangle(height)
            elif choice == '7':
                alphabet_triangle(height)
            elif choice == '8':
                hollow_triangle(height)
            elif choice == '9':
                diamond_pattern(min(height, 8))
            elif choice == '10':
                fibonacci_triangle(min(height, 6))
            elif choice == '11':
                char = input("Enter character to use: ").strip()
                if char:
                    custom_character_triangle(height, char[0])
                else:
                    custom_character_triangle(height, '#')
            elif choice == '12':
                display_all_patterns(height)
            elif choice == '13':
                print("Thank you for using Triangle Pattern Generator!")
                break
            else:
                print("Invalid choice! Please try again.")
            
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Goodbye!")
            break
        
        # Ask to continue
        if choice != '13':
            continue_choice = input("\nGenerate another pattern? (y/n): ").lower()
            if continue_choice != 'y':
                print("Thank you for using Triangle Pattern Generator!")
                break

# Quick demo function
def quick_demo():
    """Run a quick demo of the pattern generator"""
    print("=== QUICK DEMO ===")
    demo_height = 5
    
    patterns = [
        ("Right Triangle", right_triangle),
        ("Inverted Right Triangle", inverted_right_triangle),
        ("Centered Triangle", centered_triangle),
        ("Number Triangle", number_triangle),
        ("Alphabet Triangle", alphabet_triangle)
    ]
    
    for name, pattern_func in patterns:
        print(f"\n{name}:")
        pattern_func(demo_height)

# Run the program
if __name__ == "__main__":
    print("Welcome to Triangle Pattern Generator!")
    
    # Show quick demo option
    demo_choice = input("Would you like to see a quick demo? (y/n): ").lower()
    if demo_choice == 'y':
        quick_demo()
        print("\n" + "="*50)
    
    # Start main program
    pattern_generator()