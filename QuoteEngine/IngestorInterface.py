"""Provides a base class for different file ingestor subclasses.

The `IngestorInterface` implements `ABC` from the abstract base class (abc)
library and the `abstractmethod` decorator to help ensure a consistent
structure for subclasses. The `can_ingest` method determines if a file from
a provided path can be ingested by the class when checking it against the
list of allowed extensions. The `parse` method is determined by the subclasses
and is required.
"""
from typing import List
from abc import ABC, abstractmethod
from .QuoteModel import QuoteModel


class IngestorInterface(ABC):
    """A base class used to import and parse a given file type.
    
    The `can_ingest` method determines if the file extension for the file in
    the provided `path` is allowed. This is checked against the
    `allowed_extensions` list.

    The `parse` method will extract data from the given file once it has been determined it can be ingested. This will be set by the subclasses.
    """
    
    allowed_extensions = []

    @classmethod
    def can_ingest(cls, path: str) -> bool:
        """Return a bool on whether a file can be ingested."""
        extension = path.split('.')[-1]
        return extension in cls.allowed_extensions

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Return a collection of `QuoteModel` objects."""
        pass
