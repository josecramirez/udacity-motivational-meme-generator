"""Create a flask app to provide a web interface.

The `setup` function prepares by loading the preset collection of images and
quotes.

The `meme_rand` function generates a random motivational meme using the preset
collections and displays the image on the homepage.

The `meme_form` function will provide a form, when implementing a GET method,
to generate a motivational meme using a user defined set of values for the
path, quote-body and author when implementing the POST method. This is then
displayed on the `^/create` endpoint.
"""
import random
import os
import requests
from tempfile import NamedTemporaryFile, TemporaryDirectory
from flask import Flask, render_template, abort, request
from QuoteEngine import Ingestor
from MemeGenerator import MemeEngine

app = Flask(__name__)

meme = MemeEngine('./static')
os.makedirs(meme.output_path, exist_ok=True)


def setup():
    """Load all resources."""
    quote_files = ['./_data/DogQuotes/DogQuotesTXT.txt',
                   './_data/DogQuotes/DogQuotesDOCX.docx',
                   './_data/DogQuotes/DogQuotesPDF.pdf',
                   './_data/DogQuotes/DogQuotesCSV.csv']

    quotes = []
    for f in quote_files:
        quotes.extend(Ingestor.parse(f))

    images_path = "./_data/photos/dog/"

    imgs = []
    for root, dirs, files in os.walk(images_path):
        for f in files:
            if f.endswith(('.jpg', '.jpeg', '.png')):
                imgs.append(os.path.join(root, f))

    return quotes, imgs


quotes, imgs = setup()


@app.route('/')
def meme_rand():
    """Generate a random meme."""
    img = random.choice(imgs)
    quote = random.choice(quotes)
    path = meme.make_meme(img, quote.body, quote.author)
    return render_template('meme.html', path=path)


@app.route('/create', methods=['GET'])
def meme_form():
    """User input for meme information."""
    return render_template('meme_form.html')


@app.route('/create', methods=['POST'])
def meme_post():
    """Create a user defined meme."""
    path = None
    image_url = request.form.get('image_url', random.choice(imgs))
    body = request.form.get('body', random.choice(quotes).body)
    author = request.form.get('author', random.choice(quotes).author)
    response = requests.get(image_url)

    if response.status_code == requests.codes.ok:
        with (
            TemporaryDirectory(dir='./') as d,
            NamedTemporaryFile(suffix='.jpg', dir=d) as f
        ):
            f.write(response.content)
            path = meme.make_meme(f.name, body, author)

    return render_template('meme.html', path=path)

if __name__ == "__main__":
    app.run()
