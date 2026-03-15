
import streamlit as st
from agent import run_agent
from config import AVAILABLE_MODELS
from tools.image_tool import generate_image

st.set_page_config(page_title="Local AI Workstation")

st.title("Local AI Workstation")

model = st.sidebar.selectbox("Model", AVAILABLE_MODELS)

st.sidebar.markdown("Max models running: 3")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for m in st.session_state.messages:

    with st.chat_message(m["role"]):
        st.markdown(m["content"])

prompt=st.chat_input("Ask something")

if prompt:

    st.session_state.messages.append({"role":"user","content":prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    response=run_agent(model,prompt)

    if isinstance(response,str) and "IMAGE_REQUEST:" in response:

        img_prompt=response.split("IMAGE_REQUEST:")[1].strip()

        path=generate_image(img_prompt)

        with st.chat_message("assistant"):
            st.image(path)

        st.session_state.messages.append({
        "role":"assistant",
        "content":"Generated image: "+img_prompt
        })

    else:

        with st.chat_message("assistant"):
            st.markdown(response)

        st.session_state.messages.append({
        "role":"assistant",
        "content":response
        })
