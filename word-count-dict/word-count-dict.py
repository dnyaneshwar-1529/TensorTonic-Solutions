def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    word_count = {}
    for sentence in sentences:
        for word in sentence:
            if(word in word_count):
                word_count[word] += 1;
            else:
                word_count[word] = 1;
    return word_count
    pass