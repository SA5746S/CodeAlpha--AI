# import streamlit as st
# from deep_translator import GoogleTranslator
# from gtts import gTTS
# import tempfile
# import os

# # Streamlit App Configuration
# st.set_page_config(page_title="Language Translator", page_icon="🌍")
# st.title("🌍 Language Translation Tool (AI Project)")
# st.write("Translate text between languages easily using Google Translator API via Deep Translator.")

# # Input text
# text = st.text_area("📝 Enter text to translate:")

# # Select languages
# langs = ['auto', 'en', 'hi', 'bn', 'fr', 'es', 'de', 'ja', 'ko', 'ru', 'zh-CN']
# col1, col2 = st.columns(2)
# with col1:
#     src = st.selectbox("Select source language", langs, index=0)
# with col2:
#     dest = st.selectbox("Select target language", langs, index=2)

# # Translate
# if st.button("🔄 Translate"):
#     if text.strip() == "":
#         st.warning("Please enter some text to translate.")
#     else:
#         try:
#             translated = GoogleTranslator(source=src, target=dest).translate(text)
#             st.subheader("✅ Translated Text:")
#             st.success(translated)

#             # Text-to-Speech
#             tts = gTTS(translated, lang=dest if dest != 'auto' else 'en')
#             with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
#                 tts.save(tmp_file.name)
#                 st.audio(tmp_file.name, format="audio/mp3")
#                 os.remove(tmp_file.name)

#         except Exception as e:
#             st.error(f"Translation Error: {str(e)}")


import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import os

# Streamlit App Configuration
st.set_page_config(page_title="AI Language Translator", page_icon="🌍", layout="centered")

# App Header
st.title("🌍 Language Translation Tool (AI Mini Project)")
st.write("Developed by **Shibnath Sahoo** | Translate text between languages easily using AI 💬")

st.markdown("---")

# Text Input
text = st.text_area("📝 Enter text to translate:")

# Language Selection
langs = {
    'Auto': 'auto',
    'English': 'en',
    'Hindi': 'hi',
    'Bengali': 'bn',
    'French': 'fr',
    'Spanish': 'es',
    'German': 'de',
    'Japanese': 'ja',
    'Korean': 'ko',
    'Russian': 'ru',
    'Chinese': 'zh-CN'
}

col1, col2 = st.columns(2)
with col1:
    src_name = st.selectbox("🌐 Source Language", list(langs.keys()), index=0)
with col2:
    dest_name = st.selectbox("🎯 Target Language", list(langs.keys()), index=2)

src = langs[src_name]
dest = langs[dest_name]

# Translate Button
if st.button("🔄 Translate"):
    if text.strip() == "":
        st.warning("⚠️ Please enter some text to translate.")
    else:
        try:
            # Perform Translation
            translated = GoogleTranslator(source=src, target=dest).translate(text)

            # Display Result
            st.subheader("✅ Translated Text:")
            st.success(translated)

            # Text-to-Speech (TTS)
            tts_lang = dest if dest != 'auto' else 'en'
            tts = gTTS(translated, lang=tts_lang)
            tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
            tts.save(tmp_file.name)

            # Play Audio
            st.audio(tmp_file.name, format="audio/mp3")
            st.info("🎧 Audio generated successfully!")

        except Exception as e:
            st.error(f"❌ Translation Error: {str(e)}")

st.markdown("---")
st.caption("💡 Powered by Deep Translator & gTTS | Streamlit App by Shibnath Sahoo")
