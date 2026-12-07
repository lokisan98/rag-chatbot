from pypdf import PdfReader

path = "../data/NeuralNetworks.pdf"

def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for i,page in enumerate(reader.pages):
        pages.append({"text": page.extract_text(), "page": i + 1}) 
    return pages



def remove_short_pages(pages,min_character = 30):
    clean_pages = []
    for p in pages:
        if len(p["text"])>min_character:
            clean_pages.append(p)
    return clean_pages


if __name__ == "__main__":
    pages = load_pdf(path)
    clean_pages = remove_short_pages(pages)
    print(len(pages), "->", len(clean_pages))