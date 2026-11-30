import json
from datetime import datetime


#
# 파일 로드
#
with open(
    "data/error_master.json",
    "r",
    encoding="utf-8"
) as f:

    error_master = json.load(f)


try:

    with open(
        "data/field_experience.json",
        "r",
        encoding="utf-8"
    ) as f:

        field_exp = json.load(f)

except:

    field_exp = {}


while True:

    print("\n" + "=" * 60)

    code = input(
        "Error Code 입력(q=종료) : "
    ).strip()

    if code.lower() == "q":
        break

    print("\n" + "=" * 60)

    #
    # Error Master 조회
    #
    if code in error_master:

        item = error_master[code]

        print(
            f"\nError Code : {code}"
        )

        print(
            f"Occurrence : {item['occurrence_count']}"
        )

        print(
            f"ICC Count : {item['icc_count']}"
        )

        print(
            f"\nBest Message"
        )

        print(
            f"  {item['best_message']}"
        )

        print(
            f"\nProducts"
        )

        for p in item["products"]:

            print(
                f"  - {p}"
            )

        print(
            f"\nOperation Modes"
        )

        for m in item["operation_modes"]:

            print(
                f"  - {m}"
            )

    else:

        print(
            "\nError Master 없음"
        )

    #
    # 현장 경험 조회
    #
    print(
        "\n" + "=" * 60
    )

    print(
        "FIELD EXPERIENCE"
    )

    if code in field_exp and field_exp[code]:

        for idx, exp in enumerate(
            field_exp[code],
            start=1
        ):

            print(
                f"\n[{idx}]"
            )

            print(
                f"Cause     : {exp['cause']}"
            )

            print(
                f"Solution  : {exp['solution']}"
            )

            print(
                f"Machine   : {exp['machine']}"
            )

            print(
                f"Author    : {exp['author']}"
            )

            print(
                f"CreatedAt : {exp['created_at']}"
            )

    else:

        print(
            "\n등록된 사례 없음"
        )

    #
    # 사례 등록
    #
    answer = input(
        "\n사례 등록? (y/n) : "
    ).strip().lower()

    if answer != "y":

        continue

    cause = input(
        "원인 : "
    ).strip()

    solution = input(
        "조치 : "
    ).strip()

    machine = input(
        "장비 : "
    ).strip()

    author = input(
        "작성자 : "
    ).strip()

    if code not in field_exp:

        field_exp[code] = []

    field_exp[code].append({

        "cause":
            cause,

        "solution":
            solution,

        "machine":
            machine,

        "author":
            author,

        "created_at":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )
    })

    with open(
        "data/field_experience.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            field_exp,
            f,
            ensure_ascii=False,
            indent=2
        )

    print(
        "\n저장 완료"
    )
