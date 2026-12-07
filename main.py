import streamlit as st
import numpy as np

with st.chat_message("user"):
    st.write("Hello 👋")
    st.bar_chart(np.random.randn(30, 3))