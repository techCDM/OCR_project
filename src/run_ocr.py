
import json
import argparse
from pathlib import Path

import pandas as pd

from rapidocr_onnxruntime import RapidOCR

from ocr_parser import (
    preprocess_screen,
    group_ocr_lines,
    parse_error_memory,
    normalize_fields,
)


OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

def save_outputs(records):

    if not records:
        print("추출된 레코드가 없습니다.")
        return

def merge_existing(new_data, json_path):

    if not json_path.exists():
        return new_data

    with open(json_path, "r", encoding="utf-8") as f:
        old = json.load(f)

    merged = {row["id"]: row for row in old}

    for row in new_data:
        merged[row["id"]] = row

    return list(merged.values())


def save_outputs(records):

    if not records:
        print("OCR 인식은 되었지만 추출된 에러 데이터가 없습니다.")
        return
    
    cols = [
        "id",
        "source_image",
        "extracted_at",
        "date",
        "time",
        "state",
        "error_code",
        "message",
    ]

    json_file = OUTPUT_DIR / "error_memory.json"

    records = merge_existing(records, json_file)

    with open(
        json_file,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            records,
            f,
            ensure_ascii=False,
            indent=2,
        )

    df = pd.DataFrame(records)[cols]

    #
    # 문자열 유지
    #
    df["time"] = df["time"].astype(str)
    df["error_code"] = df["error_code"].astype(str)

    csv_file = OUTPUT_DIR / "error_memory.csv"

    df.to_csv(
        csv_file,
        index=False,
        encoding="utf-8-sig",
    )

    xlsx_file = OUTPUT_DIR / "error_memory.xlsx"

    with pd.ExcelWriter(
        xlsx_file,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Errors"
        )

        ws = writer.book["Errors"]

        #
        # 선행 0 유지
        #
        for row in ws.iter_rows(min_row=2):

            row[4].number_format = "@"
            row[6].number_format = "@"

    print(f"saved : {len(records)} records")


def process_image(image_path):

    engine = RapidOCR()

    image = preprocess_screen(image_path)

    result, _ = engine(image)
    print("OCR RESULT")
    import json

    with open(
        "output/raw_ocr.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            result,
            f,
            ensure_ascii=False,
            indent=2
        )

    if result is None:
        return []

    lines = group_ocr_lines(result)

    parsed = parse_error_memory(lines)

    records = normalize_fields(
        parsed,
        Path(image_path).name
    )

    return records


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input-dir",
        default="images"
    )

    args = parser.parse_args()

    all_records = []

    for image in Path(args.input_dir).glob("*"):

        if image.suffix.lower() not in [
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp",
        ]:
            continue

        try:

            data = process_image(str(image))

            all_records.extend(data)

        except Exception as ex:

            print(
                f"ERROR {image.name}: {ex}"
            )

    save_outputs(all_records)


if __name__ == "__main__":
    main()
