# Profile Card
name = input("Enter your name: ")
age = input("Enter your age: ")
language = input("Enter your favorite programming language: ")

print("\n" + "+" + "-" * 45 + "+")
print(f"|{'MY PROFILE CARD':^45}|")
print("+" + "-" * 45 + "+")
print(f"| {'Name':<18} | {name:<23} |")
print(f"| {'Age':<18} | {age:<23} |")
print(f"| {'Favorite Language':<18} | {language:<23} |")
print("+" + "-" * 45 + "+")
