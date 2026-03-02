"""
streamlit_app.py - Streamlit UI for the Similar Things App for Kids
"""

import streamlit as st
import json
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Similar Things App for Kids 🌟", page_icon="🔍", layout="wide")

st.markdown("""
<style>
    .main-title { font-size: 3rem; font-weight: 800; text-align: center;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .subtitle { text-align: center; font-size: 1.2rem; color: #888; margin-bottom: 2rem; }
    .item-card { background: linear-gradient(135deg, #f5f7fa, #c3cfe2); border-radius: 15px;
        padding: 1rem 1.2rem; margin: 0.4rem 0; border-left: 5px solid #4ECDC4; }
    .comparison-box { background: linear-gradient(135deg, #ffecd2, #fcb69f);
        border-radius: 15px; padding: 1.5rem; font-size: 1.05rem; line-height: 1.7; }
    .badge { display: inline-block; background: #4ECDC4; color: white; border-radius: 20px;
        padding: 2px 12px; font-size: 0.8rem; font-weight: 600; margin-left: 8px; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource(show_spinner="🔄 Loading AI model & building vector database...")
def load_app():
    from main import SimilarThingsApp
    return SimilarThingsApp()


def check_dataset():
    return os.path.exists("kids_dataset.json")


st.markdown('<h1 class="main-title">🔍 Similar Things App</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Discover amazing similarities between things — made for curious kids! 🚀</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## ⚙️ Setup")
    groq_key = st.text_input("🔑 Groq API Key", type="password",
                              value=os.getenv("GROQ_API_KEY", ""),
                              help="Your Groq API key from console.groq.com")
    if groq_key:
        os.environ["GROQ_API_KEY"] = groq_key

    st.divider()
    st.markdown("### 📦 Dataset")
    if check_dataset():
        with open("kids_dataset.json") as f:
            data = json.load(f)
        st.success(f"✅ Dataset loaded — {len(data)} items")
    else:
        st.warning("⚠️ No dataset found")
        if st.button("🎲 Generate Dataset", use_container_width=True):
            if not groq_key:
                st.error("Please enter your Groq API key first!")
            else:
                with st.spinner("Generating dataset... ~2 minutes ⏳"):
                    from data_generator import generate_kids_dataset
                    generate_kids_dataset()
                st.success("✅ Dataset generated!")
                st.rerun()

    st.divider()
    st.info("Built with **LangChain** + **Groq** + **ChromaDB** + **Streamlit**")

if not groq_key:
    st.warning("👈 Please enter your Groq API key in the sidebar!")
    st.stop()

if not check_dataset():
    st.warning("👈 Please generate the dataset from the sidebar first!")
    st.stop()

app = load_app()
all_items = app.get_all_item_names()
all_categories = app.get_all_categories()

tab1, tab2, tab3, tab4 = st.tabs(["🔍 Find Similar", "⚖️ Compare Two", "🗂️ Browse Categories", "🎲 Random"])

with tab1:
    st.subheader("🔍 Find Things Similar To...")
    col1, col2 = st.columns([3, 1])
    with col1:
        selected_item = st.selectbox("Choose an item:", all_items, key="find_item")
    with col2:
        n_results = st.slider("Results", 1, 8, 4)
    if st.button("🚀 Find Similar!", use_container_width=True):
        with st.spinner("🤖 Searching..."):
            item_data, similar = app.find_similar_items(selected_item, n=n_results)
        if item_data:
            st.markdown(f"### 📌 **{item_data['item']}**")
            st.markdown(f'<div class="item-card">🏷️ <b>{item_data["category"]}</b><br>{item_data["description"]}</div>', unsafe_allow_html=True)
            st.markdown(f"### 🌟 {len(similar)} Similar Items:")
            for i, s in enumerate(similar, 1):
                st.markdown(f'<div class="item-card">#{i} <b>{s["item"]}</b><span class="badge">{s["category"]}</span><br><small>{s["description"]}</small></div>', unsafe_allow_html=True)

with tab2:
    st.subheader("⚖️ Compare Two Things")
    col1, col2 = st.columns(2)
    with col1:
        item1 = st.selectbox("First item:", all_items, key="cmp1")
    with col2:
        item2 = st.selectbox("Second item:", all_items, index=1, key="cmp2")
    if st.button("✨ Compare Now!", use_container_width=True):
        if item1 == item2:
            st.warning("Please choose two different items!")
        else:
            with st.spinner("🤖 Generating comparison..."):
                result = app.compare_items(item1, item2)
            st.markdown(f'<div class="comparison-box">{result.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)

with tab3:
    st.subheader("🗂️ Browse by Category")
    chosen_cat = st.selectbox("Choose a category:", all_categories)
    if chosen_cat:
        items_in_cat = app.get_items_by_category(chosen_cat)
        st.markdown(f"### {len(items_in_cat)} items in **{chosen_cat}**")
        cols = st.columns(2)
        for i, item in enumerate(items_in_cat):
            with cols[i % 2]:
                st.markdown(f'<div class="item-card"><b>🔹 {item["item"]}</b><br><small>{item["description"]}</small></div>', unsafe_allow_html=True)

with tab4:
    st.subheader("🎲 Random Items")
    n_rand = st.slider("How many?", 2, 10, 5)
    if st.button("🎰 Surprise Me!", use_container_width=True):
        cols = st.columns(2)
        for i, item in enumerate(app.get_random_items(n=n_rand)):
            with cols[i % 2]:
                st.markdown(f'<div class="item-card"><b>🌈 {item["item"]}</b><span class="badge">{item["category"]}</span><br><small>{item["description"]}</small></div>', unsafe_allow_html=True)

st.divider()
st.markdown("<center><small>Built with ❤️ using LangChain · Groq · ChromaDB · Streamlit</small></center>", unsafe_allow_html=True)
