print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

score = 0

# Check password length
if len(password) >= 8:
    score += 1
else:
    print("❌ Password should contain at least 8 characters.")

# Check uppercase letters
if any(char.isupper() for char in password):
    score += 1
else:
    print("❌ Add at least one uppercase letter.")

# Check lowercase letters
if any(char.islower() for char in password):
    score += 1
else:
    print("❌ Add at least one lowercase letter.")

# Check numbers
if any(char.isdigit() for char in password):
    score += 1
else:
    print("❌ Add at least one number.")

# Check special characters
if any(not char.isalnum() for char in password):
    score += 1
else:
    print("❌ Add at least one special character.")

# Display password strength
print("\n===== PASSWORD ANALYSIS =====")

if score <= 2:
    print("Password Strength: WEAK")
elif score <= 4:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")

print("Score:", score, "/ 5")