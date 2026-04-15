"""Create a command line interface for the motivational meme app.

The cli can take the following three parameters:
- path - path to an image file
- body - the text of the quote
- author - the author of the quote
If none are provided, then one is generated using preset collection of values.
"""
import os
import random
import argparse
from QuoteEngine import Ingestor, QuoteModel
from MemeGenerator import MemeEngine


def generate_meme(path=None, body=None, author=None):
    """Generate a meme given an path and a quote."""
    img = None
    quote = None

    if path is None:
        images = "./_data/photos/dog/"
        imgs = []
        for root, dirs, files in os.walk(images):
            imgs = [os.path.join(root, name) for name in files]

        img = random.choice(imgs)
    else:
        img = path[0]

    if body is None:
        quote_files = ['./_data/DogQuotes/DogQuotesTXT.txt',
                       './_data/DogQuotes/DogQuotesDOCX.docx',
                       './_data/DogQuotes/DogQuotesPDF.pdf',
                       './_data/DogQuotes/DogQuotesCSV.csv']
        quotes = []
        for f in quote_files:
            quotes.extend(Ingestor.parse(f))

        quote = random.choice(quotes)
    else:
        if author is None:
            raise Exception('Author Required if Body is Used')
        quote = QuoteModel(body, author)

    meme = MemeEngine('./tmp')
    os.makedirs(meme.output_path, exist_ok=True)
    path = meme.make_meme(img, quote.body, quote.author)
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description='Generate a meme using a provided image, quote and author.'
    )
    parser.add_argument(
        '--path', '-p', default=None, help='Path to image file.'
    )
    parser.add_argument(
        '--body', '-b', default=None, help='The text content of a quote.'
    )
    parser.add_argument(
        '--author', '-a', default=None, help='The author of the quote.'
    )
    args = parser.parse_args()
    print(generate_meme(args.path, args.body, args.author))
