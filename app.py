import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = os.getenv("GROQ_API_URL")
MODEL_NAME = os.getenv("GROQ_MODEL", "meta-llama/llama-4-maverick-17b-128e-instruct")
DEMO_MOCK_LLM = os.getenv("DEMO_MOCK_LLM", "").lower() in ("1", "true", "yes")

def mock_recommendations(genre, language):
    base = [
        f"1. {genre.title()} Shadows - A gripping {genre.lower()} story with strong characters.",
        f"2. The Last {genre.title()} - A fast-paced {genre.lower()} novel with twists.",
        f"3. Echoes of {genre.title()} - A modern {genre.lower()} bestseller-style pick.",
        f"4. Beyond the {genre.title()} - Critically acclaimed {genre.lower()} fiction.",
        f"5. {genre.title()} Rising - A memorable {genre.lower()} read for new fans.",
    ]
    if language.lower() == "urdu":
        base = [
            f"1. {genre.title()} Ke Saaye - {genre.lower()} mein dilchasp kahani.",
            f"2. Aakhri {genre.title()} - tez raftaar aur pur-asar qissa.",
            f"3. {genre.title()} Ki Goonj - jadeed aur maqbool kitaab.",
            f"4. {genre.title()} Se Aage - sanjeeda aur behtareen fiction.",
            f"5. {genre.title()} Ka Urooj - naye readers ke liye behtareen intekhab.",
        ]
    base.append("[DEMO MOCK OUTPUT - not live AI. Set GROQ_API_KEY for real Groq responses.]")
    return base

def get_groq_recommendations(user_input, genre, language):
    if DEMO_MOCK_LLM or not GROQ_API_KEY or not GROQ_API_URL:
        return mock_recommendations(genre, language)
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    data = {"model": MODEL_NAME, "messages": [
        {"role": "system", "content": "You are a helpful book recommendation assistant."},
        {"role": "user", "content": user_input}
    ], "temperature": 0.7}
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
            if not content:
                return ["No recommendations received from API."]
            return [r.strip() for r in content.split("\n") if r.strip()]
        return [f"Error {response.status_code}: {response.text}"]
    except Exception as e:
        return [f"Exception occurred: {e}"]

def main():
    st.title("Book Recommendation Chatbot")
    st.write("Get personalized book recommendations in English or Urdu based on your favorite genre.")
    if DEMO_MOCK_LLM or not GROQ_API_KEY:
        st.info("Demo mode: showing deterministic mock recommendations (no Groq API call/key required).")
    genre = st.text_input("Enter the genre you're interested in (e.g., thriller, romance):")
    language = st.selectbox("Choose the language:", ["English", "Urdu"])
    if 'recommendations' not in st.session_state:
        st.session_state.recommendations = []
    if st.button("Get Recommendations"):
        if genre and language:
            user_input = f"Please provide me with the top 5 book recommendations for the {genre} genre in {language}."
            st.session_state.recommendations = get_groq_recommendations(user_input, genre, language)
        else:
            st.warning("Please enter both genre and language!")
    if st.session_state.recommendations:
        st.write("Your Top 5 Book Recommendations:")
        selected_book = st.selectbox("Select a book to read:", st.session_state.recommendations)
        if selected_book and "Error" not in selected_book and "DEMO MOCK" not in selected_book:
            st.write(f"You selected: **{selected_book}**")
            rating = st.slider("Rate the selected book (1-5):", 1, 5)
            if st.button("Submit Rating"):
                st.success(f"Thank you for rating '{selected_book}' {rating} stars!")

if __name__ == "__main__":
    main()
