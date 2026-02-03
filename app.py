import streamlit as st
import ollama

# Page configuration
st.set_page_config(
    page_title="Ollama Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Title and description
st.title("🤖 Ollama Chatbot")
st.markdown("Chat with locally running Ollama models")

# Sidebar for model selection and settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Get available models
    try:
        models_response = ollama.list()
        # Handle different possible response structures
        if isinstance(models_response, dict) and 'models' in models_response:
            available_models = [model.get('name') or model.get('model') for model in models_response['models']]
        elif isinstance(models_response, list):
            available_models = [model.get('name') or model.get('model') for model in models_response]
        else:
            available_models = []
        
        # Filter out None values
        available_models = [m for m in available_models if m]
        
        if not available_models:
            st.warning("No models found. Please pull a model using: `ollama pull llama2`")
            available_models = ["llama2"]
    except Exception as e:
        st.error(f"Error connecting to Ollama: {e}")
        st.info("Make sure Ollama is running on your system")
        available_models = ["llama2"]
    
    # Model selection
    selected_model = st.selectbox(
        "Select Model",
        available_models,
        index=0
    )
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This chatbot uses Ollama to run LLMs locally on your machine.")
    st.markdown("**How to use:**")
    st.markdown("1. Ensure Ollama is running")
    st.markdown("2. Select a model")
    st.markdown("3. Start chatting!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Stream response from Ollama
            stream = ollama.chat(
                model=selected_model,
                messages=[{"role": m["role"], "content": m["content"]} 
                         for m in st.session_state.messages],
                stream=True
            )
            
            for chunk in stream:
                if chunk['message']['content']:
                    full_response += chunk['message']['content']
                    message_placeholder.markdown(full_response + "▌")
            
            message_placeholder.markdown(full_response)
        
        except Exception as e:
            full_response = f"Error: {str(e)}\n\nPlease ensure Ollama is running and the model is available."
            message_placeholder.markdown(full_response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
