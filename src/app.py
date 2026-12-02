import json
from pathlib import Path
import pandas as pd
import streamlit as st

from run_ocr import process_image


# -----------------------------
# Data Load
# -----------------------------
with open(
    "output/error_master.json",
    "r",
    encoding="utf-8"
) as f:

    error_master = json.load(f)


# -----------------------------
# UI
# -----------------------------
st.set_page_config(
    page_title="FSE Error KB",
    layout="wide"
)

st.title(
    "🔧 FSE Error Knowledge Base"
)

# -----------------------------
# Error Code Search
# -----------------------------
code = st.text_input(
    "Error Code"
).strip()


if code:

    if code not in error_master:

        st.warning(
            "Error Code Not Found"
        )

    else:

        item = error_master[code]

        st.subheader(
            f"Error Code : {code}"
        )

        # -------------------------
        # Suggested Message
        # -------------------------
        icc_messages = item.get(
            "icc_messages",
            []
        )

        selected_message = ""

        if icc_messages:

            selected_message = st.selectbox(
                "Suggested Message",
                icc_messages
            )

        # -------------------------
        # Error Memory
        # -------------------------
        col1, col2 = st.columns(
            [5, 1]
        )

        with col1:

            error_memory = st.text_area(
                "Error Memory",
                value=selected_message,
                height=120
            )

        with col2:

            ocr_search = st.button(
                "OCR Search"
            )

        # -------------------------
        # OCR Search
        # -------------------------
        if ocr_search:

            st.markdown(
                "---"
            )

            st.markdown(
                "### OCR Search"
            )

            uploaded_file = st.file_uploader(
                "장비 사진 업로드",
                type=[
                    "jpg",
                    "jpeg",
                    "png"
                ]
            )

            if uploaded_file:

                st.image(
                    uploaded_file,
                    caption="Uploaded Image"
                )

                upload_dir = Path(
                    "uploads"
                )

                upload_dir.mkdir(
                    exist_ok=True
                )

                image_path = (
                    upload_dir
                    / uploaded_file.name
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

                    ocr_messages = []

                    for r in records:

                        if (
                            r.get(
                                "error_code"
                            ) == code
                        ):

                            msg = r.get(
                                "message",
                                ""
                            )

                            if msg:

                                ocr_messages.append(
                                    msg
                                )

                    st.markdown(
                        "### OCR Messages"
                    )

                    if ocr_messages:

                        for msg in sorted(
                            set(
                                ocr_messages
                            )
                        ):

                            st.write(
                                f"- {msg}"
                            )

                    else:

                        st.info(
                            f"{code} 관련 OCR Message 없음"
                        )

                except Exception as ex:

                    st.error(
                        str(ex)
                    )

#streamlit run src/app.py
