# Program to swap two account balances

# Accept two account balances
balance1 = float(input("Enter the balance of Account 1: "))
balance2 = float(input("Enter the balance of Account 2: "))

# Display balances before swapping
print("\nBefore swapping:")
print("Account 1 Balance:", balance1)
print("Account 2 Balance:", balance2)

# Swap using a temporary variable
temp = balance1
balance1 = balance2
balance2 = temp

# Display balances after swapping
print("\nAfter swapping:")
print("Account 1 Balance:", balance1)
print("Account 2 Balance:", balance2)