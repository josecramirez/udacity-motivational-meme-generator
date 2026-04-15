"""Provides a way to automatically determine the ingestor to use for a file.

The class Ingestor implements the `TxtIngestor`, `CSVIngestor`, `PDFIngestor`,
and `DocxIngestor` in it's collection of ingestors to use for when determining
if a file can be ingested and then parsed.
"""
from typing import List
from .QuoteModel import QuoteModel
from .TxtIngestor import TxtIngestor
from .CSVIngestor import CSVIngestor
from .PDFIngestor import PDFIngestor
from .DocxIngestor import DocxIngestor

class Ingestor:
    """A class used to automatically determine the ingestor to use for a file.
    
    The `parse` method loops through the collection of ingestors, checks if the
    file type can be ingested by the ingestor and then returns the collection
    of objects if so.
    """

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
        raise ValueError('File cannot be ingested.')
