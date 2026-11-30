import json
from collections import defaultdict
from rapidfuzz import fuzz

import re

def normalize_match_text(text):

    text = text.lower()

    text = re.sub(
        r"\(step.*",
        "",
        text
    )

    text = text.strip()

    return text


#
# OCR 데이터
#
with open(
    "output/error_memory.json",
    "r",
    encoding="utf-8"
) as f:

    ocr_data = json.load(f)

#
# ICC 데이터
#
with open(
    "output/icc_master.json",
    "r",
    encoding="utf-8"
) as f:

    icc_data = json.load(f)

master = {}

#
# OCR 통계 생성
#
ocr_groups = defaultdict(list)

for row in ocr_data:

    code = row["error_code"]

    ocr_groups[code].append(
        row["message"]
    )

#
# 모든 코드 통합
#
all_codes = set(
    list(ocr_groups.keys())
    +
    list(icc_data.keys())
)

for code in sorted(all_codes):

    field_messages = sorted(
        list(
            set(
                ocr_groups.get(
                    code,
                    []
                )
            )
        )
    )

    icc_entries = icc_data.get(
        code,
        []
    )

    icc_messages = sorted(
        list(
            {
                x["message"]
                for x in icc_entries
                if x["message"]
            }
        )
    )

    products = sorted(
        list(
            {
                x["product"]
                for x in icc_entries
                if x["product"]
            }
        )
    )

    operation_modes = sorted(
        list(
            {
                x["operation_mode"]
                for x in icc_entries
                if x["operation_mode"]
            }
        )
    )
    best_message = ""

    if icc_messages:

        #
        # ICC 메시지가 있으면
        # 가장 긴 메시지를 대표값으로 사용
        #
        best_message = max(
            icc_messages,
            key=len
        )


    elif field_messages:

        #
        # ICC가 없으면
        # OCR 메시지 사용
        #
        best_message = max(
            field_messages,
        key=len
        )
    matches = []

    for field_msg in field_messages:

        best_score = 0
        best_icc = ""

        for icc_msg in icc_messages:

            score = fuzz.ratio(
                normalize_match_text(field_msg),
                normalize_match_text(icc_msg)
            )

            if score > best_score:

                best_score = score
                best_icc = icc_msg

        if best_score >= 70:

            matches.append({

                "field": field_msg,

                "icc": best_icc,

                "score": round(
                    best_score,
                    1
                )
            })

    master[code] = {

        "matches":
            matches,

        "occurrence_count":
            len(
                ocr_groups.get(
                    code,
                    []
                )
            ),

        "icc_count":
            len(
                icc_messages
            ),

        "best_message":
            best_message,

        "field_messages":
            field_messages,

        "icc_messages":
            icc_messages,

        "products":
            products,

        "operation_modes":
            operation_modes
    }



with open(
    "output/error_master.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        master,
        f,
        ensure_ascii=False,
        indent=2
    )

print(
    f"{len(master)} codes saved"
)
