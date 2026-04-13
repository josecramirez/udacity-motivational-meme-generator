class QuoteModel:
    """A representation of a Quote.
    
    Contains a `body` attribute that is the text of the quote as well as an
    `author` attribute, which is the name of the author for the quote.
    """

    def __init__(self, body: str, author: str):
        """Create a new `QuoteModel`.
        
        :param body: text representation of the quote
        :param author: the author for the quote
        """
        self.body = body
        self.author = author

    def __repr__(self):
        """A human readable representation of the `QuoteModel`."""
        return f'<{self.body} - {self.author}>'
