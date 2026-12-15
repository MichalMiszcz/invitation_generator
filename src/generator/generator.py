import os
from os import mkdir
from pathlib import Path
import qrcode
from qrcode.constants import ERROR_CORRECT_M
from PIL import Image, ImageDraw, ImageFont

import pandas as pd

import secrets
import string


url_solo = "https://tally.so/r/GerbxQ"
url_more = "https://tally.so/r/EqPMN2"

data_file_name = "rozkład_gości.xlsx"

output_data_folder_name = "rozklad_gosci_with_id"


def generate_unique_id(existing_ids: set[str], length: int = 8) -> str:
    alphabet = string.ascii_letters + string.digits
    while True:
        new_id = ''.join(secrets.choice(alphabet) for _ in range(length))
        if new_id not in existing_ids:
            existing_ids.add(new_id)
            return new_id


def import_csv(csv_file):
    df = pd.read_excel(csv_file)
    return df

def create_table(data: pd.DataFrame):
    used_ids = set()
    data['id'] = [generate_unique_id(used_ids) for i in range(1, len(data) + 1)]
    data.to_csv(f"data/{output_data_folder_name}.csv", index=False)

def create_qrcode(data: pd.DataFrame, output_folder: str = "qrcodes"):
    output_path = Path(output_folder)

    for _, row in data.iterrows():
        user_id = row['id']

        if row["Rodzina/Duo/Solo"] == 'Solo':
            url = url_solo
            modified_url = url + f"?gosc={user_id}"

        else:
            url = url_more
            modified_url = url + f"?gosc={user_id}"

            if row["Rodzina/Duo/Solo"] == 'Rodzina':
                modified_url += "&t=g8sw3"
            else:
                modified_url += "&t=nono"

        if row["Nocleg"] == 'Tak':
            modified_url += "&n=s9qr"
        else:
            modified_url += "&n=nono"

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

# def main():
#     data = import_csv(f'data/{data_file_name}')
#     create_table(data)
#     create_qrcode(data)
#
#
# if __name__ == '__main__':
#     main()