def analyze_password(password, min_length=8, require_digit=True, require_upper=True, require_symbol=False, banned_words=None):

    if banned_words is None:
        banned_words = ["heslo", "password", "1234"]

    missing_rules = []
    total_rules = 0
    passed_rules = 0

    total_rules += 1
    if len(password) >= min_length:
        passed_rules += 1
    else:
        missing_rules.append("min_length")

    if require_digit:
        total_rules += 1
        has_digit = False
        for c in password:
            if c.isdigit():
                has_digit = True
        if has_digit:
            passed_rules += 1
        else:
            missing_rules.append("digit")

    if require_upper:
        total_rules += 1
        has_upper = False
        for c in password:
            if c.isupper():
                has_upper = True
        if has_upper:
            passed_rules += 1
        else:
            missing_rules.append("upper")

    if require_symbol:
        total_rules += 1
        symbols = "!@#$%^&*()-_=+[]{};:,.?"
        has_symbol = False
        for c in password:
            if c in symbols:
                has_symbol = True
        if has_symbol:
            passed_rules += 1
        else:
            missing_rules.append("symbol")

    total_rules += 1
    password_lower = password.lower()
    contains_banned = False

    for word in banned_words:
        if word.lower() in password_lower:
            contains_banned = True

    if not contains_banned:
        passed_rules += 1
    else:
        missing_rules.append("banned_word")

    score_percent = int((passed_rules / total_rules) * 100)
    is_strong = (len(missing_rules) == 0)

    return is_strong, score_percent, missing_rules

print(analyze_password("MojeHeslo1", 8, True, True, False, None))

print(analyze_password("MojeHeslo1", 10, require_symbol=True))

print(analyze_password("VelkePismeno9", require_symbol=False))

print(analyze_password("Admin123A", banned_words=["admin", "root"]))



