"""Provide an ingestor for the `.csv` files to produce a collection of quotes.

The CSVIngestor is a subclass of the `IngestorInterface` class. The methods it
implements, `can_ingest` and `parse`, are used to determine if a file from a
provided path can be extracted and then parsed to produce a collection of
quotes.
"""
from pandas import read_csv
from typing import List
from .QuoteModel import QuoteModel
from .IngestorInterface import IngestorInterface


class CSVIngestor(IngestorInterface):
    """A subclass of `IngestorInterface` for ingesting `.csv` files.

    The `parse` method checks to see if the provided path contains a valid .csv
    file, parses the data from it and generates a collection of `QuoteModel`
    objects.
    """

    allowed_extensions = ['csv']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Return a collection of `QuoteModel` objects from a .csv file.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """
        if not cls.can_ingest(path):
            raise ValueError('File cannot be ingested')

        quotes = []
        csv_data = read_csv(path)

        for i, row in csv_data.iterrows():
            new_quote = QuoteModel(row['body'], row['author'])
            quotes.append(new_quote)

        return quotes
