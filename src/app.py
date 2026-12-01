import json
from datetime import datetime

import streamlit as st
from pathlib import Path
import tempfile

from run_ocr import process_image

#streamlit run src/app.py
#
# 데이터 로드
#
with open(
    "output/error_master.json",
    "r",
    encoding="utf-8"
) as f:

    error_master = json.load(f)


try:

    with open(
        "output/field_experience.json",
        "r",
        encoding="utf-8"
    ) as f:

        field_exp = json.load(f)

except:

    field_exp = {}


st.set_page_config(
    page_title="FSE Error KB",
    layout="wide"
)

st.title(
    "🔧 FSE Error Knowledge Base"
)

st.markdown("## OCR Upload")

uploaded_file = st.file_uploader(
    "장비 사진 업로드",
    type=["jpg", "jpeg", "png"]
)

detected_code = ""

if uploaded_file:

    st.image(
        uploaded_file,
        caption="Uploaded Image"
    )

    temp_dir = Path(
        "uploads"
    )

    temp_dir.mkdir(
        exist_ok=True
    )

    image_path = (
        temp_dir /
        uploaded_file.name
    )

    with open(
        image_path,
        "wb"
    ) as f:

        f.write(
            uploaded_file.read()
        )
try:

    records = process_image(
        str(image_path)
    )

    if records:

        detected_code = (
            records[0]
            .get(
                "error_code",
                ""
            )
        )

        st.success(
            f"OCR Detected Error Code : {detected_code}"
        )

except Exception as ex:

    st.error(
        str(ex)
    )


manual_code = st.text_input(
    "Error Code"
)

code = (
    detected_code
    if detected_code
    else manual_code
)

if code:

    if code in error_master:

        item = error_master[code]

        st.subheader(
            f"Error Code : {code}"
        )

        st.metric(
            "Occurrence",
            item["occurrence_count"]
        )

        st.success(
            item["best_message"]
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                "### Products"
            )

            for p in item["products"]:

                st.write(
                    p
                )

        with col2:

            st.markdown(
                "### Operation Modes"
            )

            for m in item["operation_modes"]:

                st.write(
                    m
                )

        #
        # ICC Message
        #
        st.markdown(
            "### ICC Messages"
        )

        for msg in item["icc_messages"]:

            st.write(
                f"- {msg}"
            )

        #
        # Field Experience
        #
        st.markdown(
            "---"
        )

        st.markdown(
            "## Field Experience"
        )

        if code in field_exp:

            for idx, exp in enumerate(
                field_exp[code],
                start=1
            ):

                with st.expander(
                    f"Case #{idx}"
                ):

                    st.write(
                        f"Cause : {exp['cause']}"
                    )

                    st.write(
                        f"Solution : {exp['solution']}"
                    )

                    st.write(
                        f"Machine : {exp['machine']}"
                    )

                    st.write(
                        f"Author : {exp['author']}"
                    )

        else:

            st.info(
                "등록된 사례 없음"
            )

        #
        # 등록폼
        #
        st.markdown(
            "---"
        )

        st.markdown(
            "## Add Experience"
        )

        cause = st.text_area(
            "Cause"
        )

        solution = st.text_area(
            "Solution"
        )

        machine = st.text_input(
            "Machine"
        )

        author = st.text_input(
            "Author"
        )

        if st.button(
            "Save Experience"
        ):

            if code not in field_exp:

                field_exp[code] = []

            field_exp[code].append({

                "cause": cause,

                "solution": solution,

                "machine": machine,

                "author": author,

                "created_at":
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
            })

            with open(
                "output/field_experience.json",
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    field_exp,
                    f,
                    ensure_ascii=False,
                    indent=2
                )

            st.success(
                "저장 완료"
            )

    else:

        st.error(
            "Error Code Not Found"
        )
