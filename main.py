from ocr_module import extract_text_from_image
from text_analysis import count_words, count_paragraphs, average_words_per_sentence
from scoring import calculate_score
from utils import clean_text


image_path = "images/redacao4.jpg"

texto = extract_text_from_image(image_path)
texto = clean_text(texto)

print("\nTEXTO EXTRAÍDO:\n")
print(texto)

palavras = count_words(texto)
paragrafos = count_paragraphs(texto)
media = average_words_per_sentence(texto)

nota = calculate_score(palavras, paragrafos)

print("\n--- ANÁLISE ---")
print("Palavras:", palavras)
print("Parágrafos:", paragrafos)
print("Média palavras por frase:", round(media, 2))
print("Nota estimada:", nota, "/ 6")