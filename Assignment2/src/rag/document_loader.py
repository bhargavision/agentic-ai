from langchain_community.document_loaders import PyPDFLoader


def load_documents():

    files = [
        "data/Company_Policy_Document.pdf",
        "data/Pricing_Guide.pdf",
        "data/Technical_Manual.pdf",
        "data/FAQ_Document.pdf"
    ]

    docs = []

    for file in files:
        docs.extend(
            PyPDFLoader(file).load()
        )

    return docs