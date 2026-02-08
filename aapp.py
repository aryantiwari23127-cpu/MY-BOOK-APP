import streamlit as st

st.set_page_config(page_title="My Books", page_icon="📚")
st.title("📚 Aryan ki Book Library")

# Book input lene ke liye
with st.container():
    book_name = st.text_input("Book ka naam:")
    author = st.text_input("Writer ka naam:")
    
    if st.button("Save Karein"):
        if book_name and author:
            st.success(f"Dhanaywad! '{book_name}' save ho gayi.")
        else:
            st.error("Bhai, dono cheezein likho!")
            import streamlit as st
import pandas as pd
import os
import shutil

# 1. Folder Setup (PDFs save karne ke liye)
UPLOAD_DIR = "uploaded_pdfs"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

DB_FILE = "advanced_library.csv"
if not os.path.exists(DB_FILE):
    pd.DataFrame(columns=["ID", "Title", "Author", "Category", "File_Path"]).to_csv(DB_FILE, index=False)

st.set_page_config(page_title="PDF Resource Manager", layout="wide")

# Header
st.title("📚 Aryan's Digital Library & PDF Vault")
st.markdown("---")

# --- SIDEBAR: Upload Section ---
st.sidebar.header("📤 Upload New Resource")
with st.sidebar.form("upload_form", clear_on_submit=True):
    title = st.text_input("Book/Document Title")
    author = st.text_input("Author/Source")
    category = st.selectbox("Category", ["Study Material", "Novel", "Notes", "Official", "Other"])
    uploaded_file = st.file_uploader("Select PDF File", type=["pdf"])
    submit = st.form_submit_button("Upload to Vault")

if submit:
    if title and uploaded_file:
        # File ko local folder mein save karna
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Database update karna
        df = pd.read_csv(DB_FILE)
        new_id = len(df) + 1
        new_row = pd.DataFrame([[new_id, title, author, category, file_path]], 
                               columns=["ID", "Title", "Author", "Category", "File_Path"])
        new_row.to_csv(DB_FILE, mode='a', index=False, header=False)
        st.sidebar.success(f"Done! {title} is now in your library.")
    else:
        st.sidebar.error("Title aur PDF dono zaroori hain!")

# --- MAIN DASHBOARD ---
df = pd.read_csv(DB_FILE)

# Stats
st.info(f"Total Resources Available: {len(df)}")

# Search bar
search = st.text_input("🔍 Search documents by name or author...")
if search:
    df = df[df['Title'].str.contains(search, case=False) | df['Author'].str.contains(search, case=False)]

# Table Display
if not df.empty:
    for index, row in df.iterrows():
        with st.container():
            col1, col2, col3, col4 = st.columns([1, 3, 2, 2])
            col1.write(f"#{row['ID']}")
            col2.write(f"**{row['Title']}**")
            col3.write(f"👤 {row['Author']}")
            
            # File Open Button
            with open(row['File_Path'], "rb") as f:
                btn = col4.download_button(
                    label="📖 View/Download PDF",
                    data=f,
                    file_name=os.path.basename(row['File_Path']),
                    mime="application/pdf"
                )
            st.divider()
else:
    st.warning("Library khali hai. Sidebar se PDF upload karein!")