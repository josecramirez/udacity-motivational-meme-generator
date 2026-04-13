from typing import List
from docx import Document
from .QuoteModel import QuoteModel
from .IngestorInterface import IngestorInterface


class DocxIngestor(IngestorInterface):
    """A subclass of `IngestorInterface` for ingesting `.docx` files.

    The `parse` method checks to see if the provided path contains a valid
    .docx file, parses the data from it and generates a collection of
    `QuoteModel` objects.
    """

    allowed_extensions = ['docx']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Returns a collection of `QuoteModel` objects from a .docx file.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """

        if not cls.can_ingest(path):
            raise OSError('file cannot be ingested')

        quotes = []
        doc = Document(path)

        for paragraph in doc.paragraphs:
            line = [text.strip() for text in paragraph.text.split('-')]
            new_quote = QuoteModel(line[0], line[1])
            quotes.append(new_quote)

        return quotes
