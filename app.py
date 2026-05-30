"""Streamlit web UI for English-to-Hindi translation."""

import streamlit as st

from translator import MODEL_NAME, translate_text

st.set_page_config(
    page_title="English to Hindi Translator",
    page_icon="🇮🇳",
    layout="centered",
)

st.title("English to Hindi Translator")
st.caption(f"Powered by Hugging Face Transformers ({MODEL_NAME})")


@st.cache_resource(show_spinner="Loading translation model...")
def _load_cached_model():
    from translator import load_model

    return load_model()


def main() -> None:
    st.markdown(
        "Enter English text below and click **Translate** to get a Hindi translation "
        "using a pre-trained MarianMT Transformer model."
    )

    english_text = st.text_area(
        "English text",
        placeholder="Type or paste English text here...",
        height=150,
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        translate_clicked = st.button("Translate", type="primary", use_container_width=True)
    with col2:
        clear_clicked = st.button("Clear", use_container_width=True)

    if clear_clicked:
        st.session_state.pop("last_translation", None)
        st.rerun()

    if translate_clicked:
        if not english_text.strip():
            st.warning("Please enter some English text to translate.")
        else:
            try:
                _load_cached_model()
                with st.spinner("Translating..."):
                    hindi = translate_text(english_text)
                st.session_state["last_translation"] = hindi
            except Exception as exc:
                st.error(f"Translation failed: {exc}")

    if hindi_output := st.session_state.get("last_translation"):
        st.subheader("Hindi translation")
        st.text_area(
            "Hindi text",
            value=hindi_output,
            height=150,
            disabled=True,
        )
        st.download_button(
            label="Download translation",
            data=hindi_output,
            file_name="translation.txt",
            mime="text/plain",
        )


if __name__ == "__main__":
    main()
