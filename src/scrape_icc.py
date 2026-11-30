import json
import time
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()

driver.get(
    "https://fmcemea.sharepoint.com/sites/FMEICCCorporateInformation/Portal"
)

input(
    "로그인 완료 후 엔터"
)

with open(
    "output/error_codes.json",
    "r",
    encoding="utf-8"
) as f:

    error_codes = json.load(f)
   
master = {}

try:

    with open(
        "output/icc_master_raw.json",
        "r",
        encoding="utf-8"
    ) as f:

        master = json.load(f)

except:

    master = {}

for code in error_codes:

    if code in master:

        print(
            f"{code} => 이미 수집됨"
        )

        continue

    try:

        search_box = driver.find_element(
            By.CSS_SELECTOR,
            "#modernSearchPageSearchBoxInput"
        )

        search_box.clear()

        search_box.send_keys(code)

        search_box.send_keys(
            Keys.ENTER
        )

        time.sleep(3)

        try:

            driver.find_element(
                By.CSS_SELECTOR,
                "#Troubleshooting"
            ).click()

            time.sleep(2)

        except:
            pass

        details = driver.find_elements(
            By.CSS_SELECTOR,
            "span.tnp-document-details"
        )

        results = []

        for d in details:

            txt = d.text

            if "Error Memory:" not in txt:
                continue

            if (
                "n. a." in txt.lower()
                or "no entry" in txt.lower()
                or "n/a" in txt.lower()
            ):
                continue 

            m = re.search(
                r"Error Memory:\s*(\d+)",
                txt
            )

            if not m:
                continue

            found_code = m.group(1)

            if found_code != code:
                continue

            results.append(txt)

        master[code] = results

        print(
            code,
            len(results)
        )

    except Exception as ex:

        print(
            code,
            ex
        )

with open(
    "output/icc_master_raw.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        master,
        f,
        ensure_ascii=False,
        indent=2
    )

print("완료")


# OCR 실행 - error_memory.json
#         ↓
# export_codes.py
#         ↓
# error_codes.json
#         ↓
# scrape_icc.py
#         ↓
# icc_master_raw.json
#         ↓
# build_icc_master.py
#         ↓
# icc_master.json
