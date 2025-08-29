# app.py
import streamlit as st
from datetime import datetime
import json
from llm_provider import OllamaProvider
from personality import CodingTutorPersonality, PersonalityManager
from memory import ConversationMemory

# Page configuration
st.set_page_config(
    page_title="Custom Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
def initialize_session_state():
    """Initialize all session state variables"""
    if "memory" not in st.session_state:
        st.session_state.memory = ConversationMemory(max_messages=20)
    
    if "current_personality" not in st.session_state:
        st.session_state.current_personality = "coding_tutor"
    
    if "llm_provider" not in st.session_state:
        st.session_state.llm_provider = None
    
    if "personality_manager" not in st.session_state:
        st.session_state.personality_manager = PersonalityManager()
    
    if "conversation_started" not in st.session_state:
        st.session_state.conversation_started = False

@st.cache_resource
def get_llm_provider():
    """Get and cache the LLM provider"""
    provider = OllamaProvider()
    return provider

def display_message(role: str, content: str, timestamp: datetime = None):
    """Display a chat message"""
    with st.chat_message(role):
        st.markdown(content)
        if timestamp and st.session_state.get("show_timestamps", False):
            st.caption(f"*{timestamp.strftime('%H:%M:%S')}*")

def main():
    st.title("🤖 Custom AI Chatbot")
    st.markdown("*Intelligent conversations with specialized AI personalities*")
    
    # Initialize session state
    initialize_session_state()
    
    # Get components
    provider = get_llm_provider()
    personality_manager = st.session_state.personality_manager
    memory = st.session_state.memory
    
    # Sidebar configuration
    with st.sidebar:
        st.header("🎭 Personality & Settings")
        
        # Personality selection
        personality_info = personality_manager.get_personality_info()
        personality_options = {info["display_name"]: name for name, info in personality_info.items()}
        
        selected_display_name = st.selectbox(
            "Choose AI Personality:",
            options=list(personality_options.keys()),
            index=0
        )
        
        selected_personality = personality_options[selected_display_name]
        
        # Check if personality changed
        if selected_personality != st.session_state.current_personality:
            st.session_state.current_personality = selected_personality
            # Optionally clear memory when switching personalities
            if st.sidebar.button("🔄 Clear chat when switching personality"):
                memory.clear_memory()
                st.session_state.conversation_started = False
                st.rerun()
        
        # Current personality info
        current_personality_obj = personality_manager.get_personality(selected_personality)
        if current_personality_obj:
            with st.expander("ℹ️ About this personality"):
                st.write(f"**{current_personality_obj.name}**")
                st.write(current_personality_obj.description)
        
        st.divider()
        
        # LLM Provider Status
        st.subheader("🧠 AI Model Status")
        if provider.is_available():
            st.success("✅ Ollama is running")
            
            # Model selection
            available_models = provider.get_available_models()
            if available_models:
                current_model = st.selectbox(
                    "Select Model:",
                    options=available_models,
                    index=available_models.index(provider.model) if provider.model in available_models else 0
                )
                if current_model != provider.model:
                    provider.model = current_model
                    st.info(f"Switched to {current_model}")
            else:
                st.warning("No models found. Pull a model with `ollama pull llama3.2`")
        else:
            st.error("❌ Ollama not available")
            st.markdown("**To start Ollama:**")
            st.code("ollama serve")
            st.markdown("**To install models:**")
            st.code("ollama pull llama3.2")
        
        st.divider()
        
        # Memory and conversation settings
        st.subheader("💭 Conversation Settings")
        
        # Memory info
        summary = memory.get_conversation_summary()
        st.metric("Messages in memory", len(memory.messages))
        st.metric("Total messages", summary["total_messages"])
        
        if summary["total_messages"] > 0:
            duration = summary["duration_minutes"]
            st.metric("Conversation duration", f"{duration:.1f} min")
        
        # Settings
        show_timestamps = st.checkbox("Show timestamps", value=False)
        st.session_state.show_timestamps = show_timestamps
        
        memory_limit = st.slider("Memory limit", min_value=5, max_value=50, value=memory.max_messages)
        if memory_limit != memory.max_messages:
            memory.max_messages = memory_limit
        
        # Conversation controls
        st.divider()
        st.subheader("🔧 Controls")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Chat", help="Clear conversation history"):
                memory.clear_memory()
                st.session_state.conversation_started = False
                st.success("Chat cleared!")
                st.rerun()
        
        with col2:
            if st.button("💾 Export", help="Export conversation"):
                if memory.messages:
                    exported = memory.export_conversation()
                    st.download_button(
                        "📥 Download JSON",
                        data=exported,
                        file_name=f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json"
                    )
                else:
                    st.warning("No conversation to export")
    
    # Main chat interface
    if not provider.is_available():
        st.error("🚫 **Ollama is not running.** Please start it with `ollama serve` to begin chatting.")
        st.stop()
    
    # Display greeting if conversation hasn't started
    if not st.session_state.conversation_started and current_personality_obj:
        greeting = current_personality_obj.get_greeting_message()
        display_message("assistant", greeting)
        st.session_state.conversation_started = True
    
    # Display conversation history
    messages_to_display = memory.get_messages_with_timestamps()
    for msg in messages_to_display:
        timestamp = datetime.fromisoformat(msg["timestamp"]) if "timestamp" in msg else None
        display_message(msg["role"], msg["content"], timestamp)
    
    # Conversation starters (show only if no conversation yet)
    if len(memory.messages) == 0 and current_personality_obj:
        st.markdown("### 💡 Try asking:")
        starters = current_personality_obj.get_conversation_starters()
        
        # Display starters in columns
        cols = st.columns(2)
        for i, starter in enumerate(starters[:6]):  # Show first 6
            col = cols[i % 2]
            if col.button(f"💬 {starter[:50]}{'...' if len(starter) > 50 else ''}", key=f"starter_{i}"):
                # Add the starter as a user message and process it
                memory.add_message("user", starter)
                
                # Generate response
                with st.spinner("🤔 Thinking..."):
                    system_prompt = current_personality_obj.get_system_prompt()
                    context_messages = memory.get_context_for_llm(system_prompt)
                    
                    response = provider.generate_response(
                        messages=context_messages[1:],  # Skip system message as it's passed separately
                        system_prompt=system_prompt,
                        temperature=0.7
                    )
                    
                    # Add response to memory
                    memory.add_message("assistant", response)
                
                st.rerun()
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to memory and display
        memory.add_message("user", prompt)
        display_message("user", prompt)
        
        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    # Get current personality and system prompt
                    system_prompt = current_personality_obj.get_system_prompt() if current_personality_obj else None
                    
                    # Get conversation context
                    context_messages = memory.get_context_for_llm(system_prompt)
                    
                    # Generate response
                    response = provider.generate_response(
                        messages=context_messages[1:] if system_prompt else context_messages,
                        system_prompt=system_prompt,
                        temperature=0.7,
                        max_tokens=1000
                    )
                    
                    # Display response
                    st.markdown(response)
                    
                    # Add to memory
                    memory.add_message("assistant", response)
                    
                except Exception as e:
                    error_message = f"Sorry, I encountered an error: {str(e)}"
                    st.error(error_message)
                    memory.add_message("assistant", error_message)

    # Footer with helpful info
    with st.sidebar:
        st.divider()
        st.markdown("### 🚀 Quick Tips")
        st.markdown("""
        - **Switch personalities** anytime to get different expertise
        - **Export conversations** to save your chats  
        - **Adjust memory limit** to control context length
        - **Clear chat** to start fresh with any personality
        """)
        
        st.markdown("### 🔧 Troubleshooting")
        with st.expander("Common issues"):
            st.markdown("""
            **Ollama not available?**
            - Run `ollama serve` in terminal
            - Install models: `ollama pull llama3.2`
            
            **Slow responses?**
            - Try smaller models like `llama3.2:1b`
            - Reduce memory limit
            
            **Memory full?**
            - Clear chat or reduce memory limit
            - Export conversation before clearing
            """)

if __name__ == "__main__":
    main()

