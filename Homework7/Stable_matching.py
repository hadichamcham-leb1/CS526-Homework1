import sys


def clean_lines(text):
    # Return the non-blank lines of the text, without extra spaces.
    return [line.strip() for line in text.splitlines() if line.strip()]


def get_n(lines):
    # Return n from the first line, or raise ValueError if invalid.
    try:
        n = int(lines[0])
    except (ValueError, IndexError):
        raise ValueError("first line must be a positive integer")
    if n <= 0:
        raise ValueError("n is not a positive integer")
    if len(lines) != 2 * n + 1:
        raise ValueError("expected {} person lines but found {}".format(2 * n, len(lines) - 1))
    return n

def parse_people(lines, n):
    # Return the men, the women and their two preference dicts.
    rows = [line.split() for line in lines[1:]]
    men = [row[0] for row in rows[:n]]
    women = [row[0] for row in rows[n:]]
    if len(set(men)) != n or len(set(women)) != n:
        raise ValueError("a name appears more than once among the men "
                         "or among the women")
    men_prefs = {}
    women_prefs = {}
    for row in rows[:n]:
        if len(row) - 1 != n or set(row[1:]) != set(women):
            raise ValueError("man {}'s list must contain each of the {} "
                             "women exactly once".format(row[0], n))
        men_prefs[row[0]] = row[1:]
    for row in rows[n:]:
        if len(row) - 1 != n or set(row[1:]) != set(men):
            raise ValueError("woman {}'s list must contain each of the {} "
                             "men exactly once".format(row[0], n))
        women_prefs[row[0]] = row[1:]
    return men, women, men_prefs, women_prefs

def stable_matching(men, women, men_prefs, women_prefs):
    rank = {}
    for woman in women:
        rank[woman] = {man: place for place, man in enumerate(women_prefs[woman])}
    next_choice = {man: 0 for man in men}
    partner = {}
    free_men = list(men)
    while free_men:
        man = free_men.pop()
        woman = men_prefs[man][next_choice[man]]
        next_choice[man] += 1
        if woman not in partner:
            partner[woman] = man
        elif rank[woman][man] < rank[woman][partner[woman]]:
            free_men.append(partner[woman])
            partner[woman] = man
        else:
            free_men.append(man)
    return partner


if __name__ == "__main__":
    try:
        text = sys.stdin.read()
    except UnicodeDecodeError:
        print("Error: input is not readable text")
    else:
        try:
            lines = clean_lines(text)
            n = get_n(lines)
            men, women, men_prefs, women_prefs = parse_people(lines, n)
        except ValueError as error:
            print("Error:", error)
        else:
            partner = stable_matching(men, women, men_prefs, women_prefs)
            print("\n".join(lines))
            print()
            for woman in women:
                print(partner[woman], woman)