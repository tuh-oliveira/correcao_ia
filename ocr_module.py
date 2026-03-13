import pytesseract
import cv2
import numpy as np
from paddleocr import PaddleOCR

# caminho do tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\Aluno\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

# inicializar PaddleOCR
paddle = PaddleOCR(
    lang="pt",
    use_angle_cls=True,
    show_log=False
)


# =============================
# PREPROCESSAMENTO
# =============================

def preprocess_image(image_path):

    img = cv2.imread(image_path)

    # aumentar resolução
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # remover ruído de caneta
    denoise = cv2.fastNlMeansDenoising(gray, None, 30, 7, 21)

    # blur leve
    blur = cv2.GaussianBlur(denoise, (5,5), 0)

    # binarização
    thresh = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return thresh


# =============================
# OCR DIGITADO (TESSERACT)
# =============================

def extract_text_tesseract(image):

    config = r'--oem 3 --psm 6'

    texto = pytesseract.image_to_string(
        image,
        lang="por+eng",
        config=config
    )

    return texto


# =============================
# OCR MANUSCRITO (PADDLE)
# =============================

def extract_text_paddle(image_path):

    result = paddle.ocr(image_path)

    linhas = []

    for line in result:
        for word in line:
            linhas.append(word[1][0])

    texto = " ".join(linhas)

    return texto


# =============================
# DETECTAR SE OCR ESTÁ RUIM
# =============================

def ocr_quality_is_bad(texto):

    palavras = texto.split()

    if len(palavras) < 30:
        return True

    palavras_ruins = [p for p in palavras if len(p) <= 2]

    proporcao = len(palavras_ruins) / len(palavras)

    if proporcao > 0.3:
        return True

    return False


# =============================
# FUNÇÃO PRINCIPAL
# =============================

def extract_text_from_image(image_path):

    processed_img = preprocess_image(image_path)

    # tentar Tesseract primeiro
    texto = extract_text_tesseract(processed_img)

    # avaliar qualidade
    if ocr_quality_is_bad(texto):

        print("OCR ruim detectado → usando PaddleOCR para manuscrito...")

        texto = extract_text_paddle(image_path)

    return texto