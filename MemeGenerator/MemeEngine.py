import random
from PIL import Image, ImageDraw, ImageFont

class MemeEngine:
    def __init__(self, output_path: str):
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
            font = ImageFont.load_default(30)
            img = Image.open(img_path)
            ratio = width / float(img.width)
            height = int(ratio * float(img.height))
            img = img.resize((width, height), Image.NEAREST)

            draw = ImageDraw.Draw(img)
            draw.text(
                (10,10), text=f'{text} - {author}',
                font=font, fill='white'
            )
            img.save(output_img)
        except OSError as e:
            raise OSError(
                f'Unable to generate a meme: {e}'
            )

        return output_img
