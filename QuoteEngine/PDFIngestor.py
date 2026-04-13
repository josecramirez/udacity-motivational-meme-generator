import os
import random
import subprocess
from typing import List
from .QuoteModel import QuoteModel
from .IngestorInterface import IngestorInterface


class PDFIngestor(IngestorInterface):
    """A subclass of `IngestorInterface` for ingesting `.pdf` files.

    The `parse` method checks to see if the provided path contains a valid .pdf
    file, parses the data from it and generates a collection of `QuoteModel`
    objects.
    """

    allowed_extensions = ['pdf']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Returns a collection of `QuoteModel` objects from a .pdf file.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """

        if not cls.can_ingest(path):
            raise OSError('file cannot be ingested')

        quotes = []
        tmp = f'./tmp/{random.randint(0, 1000000000)}.txt'
        subprocess.run(['pdftotext', path, tmp], stdout=subprocess.PIPE)
        
        with open(tmp, 'r') as infile:
            for line in infile.readlines():
                line = line.strip('\n\r').strip()
                if len(line) > 0:
                    line = [text.strip() for text in line.split('-')]
                    new_quote = QuoteModel(line[0], line[1])
                    quotes.append(new_quote)

        os.remove(tmp)
        return quotes
