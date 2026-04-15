# Motivational Meme Generator

Generate a motivational meme image using a provided image (given as a path), the text of a quote and author of the quote. The application can be accessed through a web interface via flask implementation or a command line interface.

## Setup

This makes use of Python 3. Ideally, you'll set up an virtual environment to start at the root of the app:

```
python 3 -m venv venv
```

Once setup, you'd install the dependencies via the requirements.txt file:

```
pip install -r requirements.txt
```

This app also makes use of the `pdftotext` command line interface library. To get this installed:

MacOS - `brew install xpdf`

Linux - `sudo apt-get install -y xpdf`

Windows - Download the command line tools from https://www.xpdfreader.com/download.html and the appropriate bin folder (bin32 or bin64) to the `Path` environment variable (as shown here: https://stackoverflow.com/questions/44272416/add-a-folder-to-the-path-environment-variable-in-windows-10-with-screenshots).

## Instructions

To run the web interface, you'd run the following in a terminal while in the root of the app:

```
export FLASK_APP=app.py
flask run --host 0.0.0.0 --port 3000 --reload
```

To run the command line interface, you'd run the following in a terminal while in the root of the app:

```
python3 meme.py --path <path> --body <body> --author <author>
```

The `--path` option takes in the path to a desired image, the `--body` takes the text of the quote and the `--author` takes the name of the author for the quote. If these options are not inputted, then a random motivational meme image will be generated from a preset collection of these options.

You are able to pull the help page by implementing the `-h` flag:

```
python3 meme.py -h
usage: meme.py [-h] [--path PATH] [--body BODY] [--author AUTHOR]

Generate a meme using a provided image, quote and author.

options:
  -h, --help           show this help message and exit
  --path, -p PATH      Path to image file.
  --body, -b BODY      The text content of a quote.
  --author, -a AUTHOR  The author of the quote.
```

## Modules & Dependencies

The app implements two main custom modules:
* `MemeGenerator`
* `QuoteEngine`

The MemeGenerator module contains a single class, `MemeEngine`, that is instantiated with an output path for the motivation meme image created. The class instance is then able to generate a meme using the `make_meme()` method by taking in an `img_path`, a quote text `body`, a quote `author`, and a `width` for the generated image, which defaults to `500` pixels.

```
> meme = MemeEngine('./sample/path')
> meme.make_meme('./img/path', 'To be or not to be, that is the question.', 'Shakespeare', 700)
> './sample/path/meme.jpg'
```

The QuoteEngine module contains a number of classes:
* `QuoteModel`
* `IngestorInterface`
* `TxtIngestor`
* `PDFIngestor`
* `CSVIngestor`
* `DocxIngestor`
* `Ingestor`

The QuoteModel serves as a representation of a quote. It is instantiated by providing the quote text `body` and the `author`.

```
quote = QuoteModel('To be or not to be, that is the question.', 'Shakespeare')
```

The IngestorInterface serves as a base class for TxtIngestor, PDFIngestor, CSVIngestor and DocxIngestor. It lays the structure for the subclasses with help of the `abc` python library. It sets up a class collection variable, `allowed_extensions`, that contains the allowed extensions for the ingestor (which is set by the subclasses). The `can_ingest` method checks a provided file path against the allowed_extensions list to determine if it can be ingested. The `parse` method will extract the data from the provided file if the file can be ingested and returns a collection of QuoteModel objects. As indicated by their prefexes: The TxtIngestor is for .txt files, the PDFIngestor for .pdf files, the CSVIngestor for .csv files and the DocxIngestor for .docx files. The PDFIngestor implements the `pdftotext` cli library through a subprocess to convert a .pdf file to a .txt file, the CSVIngestor implements `pandas` to read the .csv file and the DocXIngestor implements the `python-docx` to read the .docx file.

```
> PDFIngestor.can_ingest('./path/to/file.pdf')
> True

> quotes = PDFIngestor.parse('./path/to/file.pdf')
> print(quotes)
> [<body_1 - author_1>, <body_2 - author_2>]
```

The Ingestor class is used to automatically determine which ingestor to use given a file path. It implements all four of the Ingestor classes (TxtIngestor, PDFIngestor, CSVIngestor, DocxIngestor). It will loop through them, running the `can_ingest` method to determine which one to use and then runs the `parse` method to return a collection of QuoteModel objects.

```
> quotes = Ingestor.parse('./path/to/file.txt')
> print(quotes)
> [<body_1 - author_1>, <body_2 - author_2>]
```