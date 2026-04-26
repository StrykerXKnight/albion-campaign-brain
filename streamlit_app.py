import os
from pathlib import Path

import streamlit as st
from openai import OpenAI

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

LORE_DIR = Path("lore")


def load_lore():
    lore_texts = []

    for file in LORE_DIR.glob("*.md"):
        text = file.read_text(encoding="utf-8")
        lore_texts.append(f"# Source: {file.name}\n\n{text}")

    return "\n\n---\n\n".join(lore_texts)


st.set_page_config(page_title="Albion Campaign Brain", page_icon="🧠")

st.title("🧠 Albion Campaign Brain")
st.write("Ask questions about your Albion campaign notes.")

mode = st.selectbox(
    "Mode",
    [
        "Lore Answer",
        "Session Prep",
        "Encounter Builder",
        "Recap Writer",
        "NPC Generator",
        "Clue Generator",
    ],
)

question = st.text_area(
    "What do you want to know or create?",
    placeholder="Example: What unresolved hooks involve Deep Wood?",
)

if st.button("Ask Albion Brain"):
    if not question.strip():
        st.warning("Ask a question first.")
    else:
        lore = load_lore()

        prompt = f"""
You are the Albion Campaign Brain, a private assistant for a Pathfinder 2e campaign.

Mode: {mode}

Use the campaign notes below as your source of truth.
If something is not clearly in the notes, say it is a suggestion rather than established canon.
Keep the answer practical for session preparation.

Campaign notes:
{lore}

User question:
{question}
"""

        with st.spinner("Thinking..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=prompt,
            )

        st.subheader("Answer")
        st.write(response.output_text)
