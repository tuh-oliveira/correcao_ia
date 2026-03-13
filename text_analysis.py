import re

def count_words(text):
    palavras = text.split()
    return len(palavras)

def count_paragraphs(text):

    palavras = len(text.split())

    # média comum de palavras por parágrafo em redação
    media_paragrafo = 60

    paragrafos = round(palavras / media_paragrafo)

    return max(1, paragrafos)


def average_words_per_sentence(text):

    sentences = re.split(r'[.!?]+', text)

    sentences = [s for s in sentences if s.strip()]

    words = text.split()

    if len(sentences) <= 1:
        return len(words) / max(1, len(words)//20)

    return len(words) / len(sentences)