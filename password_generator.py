import argparse
import secrets
import string


def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    """Generate a cryptographically secure random password."""
    pool = string.ascii_lowercase

    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+[]{}"

    if length < 4:
        raise ValueError("Password length should be at least 4 characters.")

    # Use secrets (not random) for cryptographic security
    password = "".join(secrets.choice(pool) for _ in range(length))
    return password


def password_strength(password):
    """Give a rough strength rating based on length and character variety."""
    variety = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ])

    if len(password) >= 16 and variety >= 3:
        return "Strong"
    elif len(password) >= 10 and variety >= 2:
        return "Moderate"
    else:
        return "Weak"


def main():
    parser = argparse.ArgumentParser(description="Generate secure random passwords.")
    parser.add_argument("-l", "--length", type=int, default=12, help="Password length (default: 12)")
    parser.add_argument("-n", "--number", type=int, default=1, help="How many passwords to generate (default: 1)")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")

    args = parser.parse_args()

    print(f"\nGenerating {args.number} password(s) of length {args.length}:\n")

    for _ in range(args.number):
        pwd = generate_password(
            length=args.length,
            use_upper=not args.no_upper,
            use_digits=not args.no_digits,
            use_symbols=not args.no_symbols,
        )
        strength = password_strength(pwd)
        print(f"  {pwd}   (strength: {strength})")

    print()


if __name__ == "__main__":
    main()
