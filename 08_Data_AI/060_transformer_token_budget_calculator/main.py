print("=== Transformer Token Budget Calculator ===")
try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print("Sum:", a + b)
    print("Difference:", a - b)
    print("Product:", a * b)
    print("Quotient:", "Cannot divide by zero" if b == 0 else a / b)
except ValueError:
    print("Please enter valid numbers.")
