import os
from os import mkdir
from pathlib import Path
import qrcode
from qrcode.constants import ERROR_CORRECT_M
from PIL import Image, ImageDraw, ImageFont

import pandas as pd

survey_url = "https://tally.so/r/WOW1WJ"
data_file_name = "names.csv"

output_data_folder_name = "Baza_Nazwisk"

def import_csv(csv_file):
    df = pd.read_csv(csv_file)
    return df

def create_table(data: pd.DataFrame):
    data['id'] = [f"ID_{i:06d}" for i in range(1, len(data) + 1)]
    data.to_csv(f"data/{output_data_folder_name}.csv", index=False)

def create_qrcode(data: pd.DataFrame, url: str, output_folder: str = "qrcodes"):
    output_path = Path(output_folder)

    for _, row in data.iterrows():
        user_id = row['id']
        modified_url = url + f"?user_id={user_id}"

        qr = qrcode.QRCode(
            version=None,
            error_correction=ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )
        qr.add_data(modified_url)
        qr.make(fit=True)

        qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
        qr_width, qr_height = qr_img.size
        bottom_padding = 30
        total_height = qr_height + bottom_padding

        final_img = Image.new("RGB", (qr_width, total_height), "white")
        final_img.paste(qr_img, (0, 0))

        font_size = 24
        try:
            font = ImageFont.truetype("calibri.ttf", font_size)
        except IOError:
            font = ImageFont.load_default()

        temp_draw = ImageDraw.Draw(qr_img)
        bbox = temp_draw.textbbox((0, 0), user_id, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        draw = ImageDraw.Draw(final_img)
        text_x = (qr_width - text_width) // 2
        text_y = qr_height + (bottom_padding - text_height) // 2 - 5

        draw.text((text_x, text_y), user_id, fill="black", font=font)

        filename = f"qr_{user_id}.png"

        if not os.path.exists(output_path):
            mkdir(output_path)

        final_img.save(output_path / filename)

        print(f"Created QR code for user: {user_id}")

def main():
    data = import_csv(f'data/{data_file_name}')
    create_table(data)
    create_qrcode(data, survey_url)


if __name__ == '__main__':
    main()