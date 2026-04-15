"""Provide an ingestor for the `.pdf` files to produce a collection of quotes.

The PDFIngestor is a subclass of the `IngestorInterface` class. The methods it
implements, `can_ingest` and `parse`, are used to determine if a file from a
provided path can be extracted and then parsed to produce a collection of
quotes.
"""
import subprocess
from typing import List
from tempfile import NamedTemporaryFile, TemporaryDirectory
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
        """Return a collection of `QuoteModel` objects from a .pdf file.

        :param path: the path to the file represented as a string
        :return: a collection of `QuoteModel` objects
        """
        if not cls.can_ingest(path):
            raise ValueError('File cannot be ingested')

        quotes = []
        with (
            TemporaryDirectory(dir='./') as d,
            NamedTemporaryFile(suffix='.txt', dir=d) as f
        ):
            tmp = f.name

            try:
                subprocess.run(['pdftotext', '-layout', path, tmp], check=True)
            except FileNotFoundError as e:
                raise OSError('Unable to run the pdftotext command.') from e
            except subprocess.CalledProcessError as e:
                raise ValueError('Couldn\'t parse the PDF file.') from e
            
            with open(tmp, 'r') as infile:
                for line in infile.readlines():
                    line = line.strip('\n\r').strip()
                    if len(line) > 0:
                        line = [text.strip() for text in line.rsplit('-', 1)]
                        new_quote = QuoteModel(line[0], line[1])
                        quotes.append(new_quote)

        return quotes
