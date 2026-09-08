# Invitation Generator

Invitation Generator is a tool for generating personalized QR codes for event invitations.

## Overview
Each guest receives a unique QR code tied to their specific guest ID. When scanned, it opens an individualized survey to collect responses directly from the attendee.

## Use Cases
Collect and organize key guest data, including:
- attendance
- dietary preferences
- accompanying person

## How to Use

1. Make survey on [tally.so](https://tally.so).
2. Insert block named: `Hidden fields` (type `/hidden` in the editor).
3. Inside the block write: 'user_id'.
4. Publish the survey and copy its URL. Paste it into the `survey_url` variable in file [generator.py](src/generator/generator.py).
5. Place your input `.csv` file in the [`src/data`](src/data) directory. Update the `input_file_name` variable in [`src/generator/generator.py`](src/generator/generator.py) with the filename.
6. (Optional) In `output_data_folder_name`, specify the directory where the updated CSV file (enriched with the generated `id` column) will be saved.
7. Run the [generator.py](src/generator/generator.py).
8. The generated QR codes with assigned user IDs will appear in the [qrcodes](src/qrcodes) folder.

## Sample file in data folder

```csv
Name, Surname
John, Doe
Mary, Carrie
Harry, Smith
```