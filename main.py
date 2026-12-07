import streamlit as st
import ollama 

"""
This is a basic bot for German conversation.
It is using models installed locally in Ollama platform. 

The embeddings are filtered out if present.

"""
st.title("Ein Konversationsbot")

@st.cache_data(ttl=300)          # don't call ollama.show() on every rerun
def get_chat_models() -> list[str]:
    """Determines Ollama models that are LLMs (and not some embeddings). 
    Embeddings are filtered out if present.

      Returns:
       A list of LLMs names that are available local
    """
    chat_models = []
    for m in ollama.list().models:
        info = ollama.show(m.model)
        caps = getattr(info, "capabilities", None) or []
        if caps:
            # Newer Ollama: trust the capabilities list
            if "completion" in caps:
                chat_models.append(m.model)
        else:
            # Older Ollama without capabilities: guess from the name/family
            family = (m.details.family or "").lower()
            name = m.model.lower()
            if not ("embed" in name or "bert" in family):
                chat_models.append(m.model)
    return sorted(chat_models)

# All available models (for the sidebar).
installed = get_chat_models()

# Set a default model
if "model" not in st.session_state:
    st.session_state["model"] = installed[0]

# Sets the left hand window (side bar) where you can select the model & reset the session through a button.
with st.sidebar:
    # Properties
    st.header("Einstellungen")
    # Dropdown
    st.selectbox(
        "Modell",
        installed,
        index=installed.index(st.session_state["model"]) if st.session_state["model"] in installed else 0,
        key="model",                 # writes the choice into st.session_state["model"]
    )
    # Session reset button
    if st.button("Neues Gespräch"):
        st.session_state.messages = []
        st.rerun()

st.caption(f"🤖 Aktuelles Modell: **{st.session_state['model']}**")

# Set the system prompt 
system_prompt= """Du bist ein deutscher KI-Assistent. Die Unterhaltung muss auf Deutsch geführt werden.
Deine Rolle ist die eines Lehrers: Alle Fehler müssen korrigiert werden.
Bitte sehen Sie, ob meine Frage richtig ist. Die Frage korrigieren Sie in Deutsch, wenn nötig. Dann beantworten Sie meine Frage.
"""
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input (:= is doing the assignment if the right hand is not None)
if prompt := st.chat_input("Hallo, wie geht's?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Ask the LLM
    response = ollama.chat(model = st.session_state["model"], messages=[
        {"role": "user", "content": prompt}, {"role":"system", "content": system_prompt}])
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response.message.content)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response.message.content})


