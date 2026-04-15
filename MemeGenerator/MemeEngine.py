"""Provide a class to generate motivational memes.

The `MemeEngine` class takes four parameters to generate a motivational
meme image: a path, a quote, an author and an image width. It then implements
the `pdftotext` cli to perform the necessary image modifications.
"""
import random
from PIL import Image, ImageDraw, ImageFont, ImageText

class MemeEngine:
    """A class used to generate motivational memes.
    
    The `make_a_meme` takes a path, quote, author and width to generate a
    motivational meme image.
    """

    def __init__(self, output_path: str):
        """Create a new `MemeEngine`."""
        self.output_path = output_path

    def make_meme(
        self, img_path: str, text: str, 
        author: str , width: int=500
    ) -> str:
        """Generate a meme image and return it's file path.

        :param img_path: path of the image to use as the base of the meme
        :param text: the contents of the quote
        :param author: the author behind the quote
        :param width: desired width of the image
        :return: a string file path of the generated meme image
        """
        output_img = f'{self.output_path}/{random.randint(0, 1000000000)}.jpg'

        try:
            font = ImageFont.load_default(20)
            img = Image.open(img_path)
            ratio = width / float(img.width)
            height = int(ratio * float(img.height))
            img = img.resize((width, height), Image.NEAREST)
            quote = f'{text} - {author}'
            text_length = int(ImageText.Text(quote, font).get_length())
            anchor_point = (
                random.randint(10, width - text_length),
                random.randint(10, height - 100)
            )
            draw = ImageDraw.Draw(img)
            draw.text(
                anchor_point, text=quote,
                font=font, fill='white'
            )
            img.save(output_img)
        except OSError as e:
            raise OSError(
                f'Unable to generate a meme: {e}'
            )

        return output_img
