import re
from PyPDF2 import PdfReader
from collections import Counter

def extract_text_from_pdf(pdf_path) -> list[str]:
  with open(pdf_path, "rb") as pdf:
    reader = PdfReader(pdf, strict=False)

    print('Pages:', len(reader.pages))
    print('-' * 10) # Divider

    pdf_text: list[str] = [page.extract_text() for page in reader.pages]

    return pdf_text

def count_words(text_list: list[str]) -> Counter:
  all_words: list[str] = []
  for text in text_list:
    split_text: list[str] = re.split(r'\s+|[,;?!.-]\s*', text.lower())
    # print(split_text)
    all_words += [word for word in split_text if word]
  return Counter(all_words)

def main():
  extracted_text: list[str] = extract_text_from_pdf("resume.pdf")
  print(extracted_text)
  counter: Counter = count_words(text_list=extracted_text)
  for page in extracted_text:
    print(page)
    print('-' * 10) #Divider
    
  for word, mention in counter.most_common(5):
    print(f"'{word:10}': {mention} times")

if __name__ == "__main__":
    main()