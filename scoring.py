def calculate_score(word_count, paragraph_count):

    score = 0

    if word_count >= 200:
        score += 2

    if paragraph_count >= 4:
        score += 2

    if word_count >= 250:
        score += 2

    return score