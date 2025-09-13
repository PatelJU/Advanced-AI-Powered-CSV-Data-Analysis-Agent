import streamlit as st
import os
import sys
import pandas as pd
from streamlit_chat import message

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import is_model_path_configured, MODEL_PATH

# Function to save uploaded files
def save_uploaded_files(uploaded_files):
    if not os.path.exists("data"):
        os.makedirs("data")

    saved_files = []
    for uploaded_file in uploaded_files:
        file_path = os.path.join("data", uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        saved_files.append(file_path)
    return saved_files

# Streamlit App
st.set_page_config(page_title="CSV Data Analysis Agent", layout="wide")

st.title("CSV Data Analysis Agent")

# Sidebar for file uploads and settings
with st.sidebar:
    st.header("Upload Your CSV Files")
    uploaded_files = st.file_uploader("Choose CSV files", accept_multiple_files=True, type="csv")

    st.header("About")
    st.info(
        "This is a comprehensive, zero-cost CSV data analysis agent that runs "
        "entirely on your local laptop. It provides advanced data analysis, "
        "visualization, predictions, and natural language querying capabilities "
        "without any API costs or cloud dependencies."
    )

# Main content
if not is_model_path_configured():
    st.error("Model path is not configured or the model file does not exist. Please check your `config.py`.")
    st.stop()

if uploaded_files:
    saved_files = save_uploaded_files(uploaded_files)
    st.success(f"Successfully uploaded {len(saved_files)} files.")

    # Display uploaded data
    for file_path in saved_files:
        st.subheader(f"Data from {os.path.basename(file_path)}")
        try:
            df = pd.read_csv(file_path)
            st.dataframe(df.head())
        except Exception as e:
            st.error(f"Error reading {os.path.basename(file_path)}: {e}")

    # Chat interface
    st.header("Chat with your data")

    if 'history' not in st.session_state:
        st.session_state['history'] = []

    if 'generated' not in st.session_state:
        st.session_state['generated'] = ["Hello! Ask me anything about your data!"]

    if 'past' not in st.session_state:
        st.session_state['past'] = ["Hey!"]

    # Display chat history
    response_container = st.container()
    container = st.container()

    with container:
        with st.form(key='my_form', clear_on_submit=True):
            user_input = st.text_input("You:", key='input', placeholder="Ask your question here...")
            submit_button = st.form_submit_button(label='Send')

        if submit_button and user_input:
            # Placeholder for LLM response
            # In the future, this will be replaced with a call to the LLM
            output = f"Echo: {user_input}"

            st.session_state['past'].append(user_input)
            st.session_state['generated'].append(output)

    if st.session_state['generated']:
        with response_container:
            for i in range(len(st.session_state['generated'])):
                message(st.session_state["past"][i], is_user=True, key=str(i) + '_user', avatar_style="big-smile")
                message(st.session_state["generated"][i], key=str(i), avatar_style="thumbs")

else:
    st.info("Please upload one or more CSV files to begin.")
