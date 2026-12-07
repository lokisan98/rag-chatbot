from data_loader import load_pdf,remove_short_pages


def make_chunks(pages,source):
    chunks = []
    for p in pages:
        chunks.append({                          # 3. build one chunk per page
            "id": f"{source}_p{p['page']}",      #    e.g. "NeuralNetworks.pdf_p53"
            "text": p["text"],                   #    copied from the page
            "page": p["page"],                   #    copied from the page
            "source": source,                    #    same for every chunk
        })
    return chunks

if __name__ == "__main__":
    pages = load_pdf("../data/NeuralNetworks.pdf")
    clean_pages = remove_short_pages(pages)
    chunks = make_chunks(clean_pages, "NeuralNetworks.pdf")


