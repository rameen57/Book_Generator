# Import required libraries
import streamlit as st
import requests
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get Groq API key, URL, and Model from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = os.getenv("GROQ_API_URL")
MODEL_NAME = os.getenv(
    "GROQ_MODEL", "meta-llama/llama-4-maverick-17b-128e-instruct"
)  # Supported Groq LLaMA 4 model

# Function to make a request to Groq API for book recommendations
def get_groq_recommendations(user_input):
    if not GROQ_API_KEY or not GROQ_API_URL:
        return "🚨 API key or URL missing. Please check your .env file."

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are a helpful book recommendation assistant."},
            {"role": "user", "content": user_input}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data)
        st.write("Response Status:", response.status_code)

        if response.status_code == 200:
            result = response.json()
            content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
            if not content:
                return "⚠️ No recommendations received from API."
            # Split recommendations into clean list
            return [r.strip() for r in content.split("\n") if r.strip()]
        else:
            return f"🚨 Error {response.status_code}: {response.text}"

    except Exception as e:
        return f"⚠️ Exception occurred: {e}"

# Streamlit UI
def main():
    st.title("📚 Book Recommendation Chatbot 🤖")
    st.write("Get personalized book recommendations in *English* or *Urdu* based on your favorite genre! 🌍📖")

    genre = st.text_input("🔍 Enter the genre you're interested in (e.g., thriller, romance):")
    language = st.selectbox("🌐 Choose the language:", ["English", "Urdu"])

    if 'recommendations' not in st.session_state:
        st.session_state.recommendations = []

    if st.button("📚 Get Recommendations"):
        if genre and language:
            user_input = f"Please provide me with the top 5 book recommendations for the {genre} genre in {language}."
            recommendations = get_groq_recommendations(user_input)

            if isinstance(recommendations, list):
                st.session_state.recommendations = recommendations
            else:
                st.session_state.recommendations = [recommendations]  # handle error message
        else:
            st.warning("⚠️ Please enter both genre and language!")

    if st.session_state.recommendations:
        st.write("*✨ Your Top 5 Book Recommendations:*")
        selected_book = st.selectbox("📖 Select a book to read:", st.session_state.recommendations)

        if selected_book and "🚨" not in selected_book:
            st.write(f"You selected: **{selected_book}**")
            rating = st.slider("⭐ Rate the selected book (1–5):", 1, 5)
            if st.button("💬 Submit Rating"):
                st.success(f"Thank you for rating '{selected_book}' {rating} stars! 🙏")
        elif "🚨" in selected_book:
            st.error(selected_book)

# Run the app
if __name__ == "__main__":
    main()
