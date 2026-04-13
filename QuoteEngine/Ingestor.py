from typing import List

from .QuoteModel import QuoteModel
from .TxtIngestor import TxtIngestor
from .CSVIngestor import CSVIngestor
from .PDFIngestor import PDFIngestor
from .DocxIngestor import DocxIngestor

class Ingestor:
    ingestors = [TxtIngestor, CSVIngestor, PDFIngestor, DocxIngestor]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Return a collection of `QuoteModel`'s from a provided file.
        
        This method will loop through the different types of Ingestors to
        determine which is the most appropriate for the provided file type.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """

        for ingestor in cls.ingestors:
            if ingestor.can_ingest(path):
                return ingestor.parse(path)
