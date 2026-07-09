# Password Generator

A command-line tool that generates cryptographically secure random passwords, using Python's `secrets` module (not `random`, which isn't safe for security-sensitive use).

## Requirements

- Python 3.6+
- No external packages needed (uses only the standard library)

## Usage

**Basic (12-character password):**
```bash
python password_generator.py
```

**Custom length:**
```bash
python password_generator.py --length 20
```

**Generate multiple passwords at once:**
```bash
python password_generator.py --number 5
```

**Exclude character types:**
```bash
python password_generator.py --no-symbols --no-digits
```

**See all options:**
```bash
python password_generator.py --help
```

## Options

| Flag | Description | Default |
|---|---|---|
| `-l`, `--length` | Password length | 12 |
| `-n`, `--number` | Number of passwords to generate | 1 |
| `--no-upper` | Exclude uppercase letters | included |
| `--no-digits` | Exclude digits | included |
| `--no-symbols` | Exclude symbols | included |

## Example Output

```
$ python password_generator.py --length 16 --number 3

Generating 3 password(s) of length 16:

  qT8#vB2$mK9!xR4z   (strength: Strong)
  pL3@nW7&hJ1*yF6c   (strength: Strong)
  zX5!kM8#tG2$wQ9v   (strength: Strong)
```

## How It Works

- Builds a character pool from lowercase letters plus any enabled categories (uppercase, digits, symbols).
- Uses `secrets.choice()` to pick characters — this draws from the OS's cryptographically secure random number generator, unlike the standard `random` module.
- Rates each generated password's strength based on length and how many character categories it draws from.

## Security Notes

- Minimum password length is enforced at 4 characters.
- For important accounts, aim for at least 16 characters with all character types enabled.
- Passwords are printed to the terminal and not saved anywhere — copy them into a password manager rather than storing them in plain text.
