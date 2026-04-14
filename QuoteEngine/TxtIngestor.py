from typing import List
from .QuoteModel import QuoteModel
from .IngestorInterface import IngestorInterface


class TxtIngestor(IngestorInterface):
    """A subclass of `IngestorInterface` for ingesting `.txt` files.

    The `parse` method checks to see if the provided path contains a valid .txt
    file, parses the data from it and generates a collection of `QuoteModel`
    objects.
    """

    allowed_extensions = ['txt']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Returns a collection of `QuoteModel` objects from a .txt file.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """

        if not cls.can_ingest(path):
            raise ValueError('File cannot be ingested')

        quotes = []

        with open(path, 'r') as infile:
            for line in infile.readlines():
                line = line.strip()
                if line:
                    line = [text.strip() for text in line.rsplit('-', 1)]
                    if len(line) == 2:
                        new_quote = QuoteModel(line[0],line[1])
                        quotes.append(new_quote)

        return quotes
