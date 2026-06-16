from langchain.text_splitter import RecursiveCharacterTextSplitter

class Chunker:
    """Split long PDF text into smaller, semantic chunks."""

    def __init__(self, chunk_size: int = 700, chunk_overlap: int = 150):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=['\n\n', '\n', ' ', '']
        )

    def chunk_text(self, text: str) -> list[str]:
        text = text.replace('\r', '\n')
        return self.splitter.split_text(text)
