# memory.py
from typing import List, Dict, Optional
import json
from datetime import datetime

class ConversationMemory:
    def __init__(self, max_messages: int = 20):
        """
        Initialize conversation memory
        
        Args:
            max_messages: Maximum number of messages to keep in memory
        """
        self.messages: List[Dict[str, str]] = []
        self.max_messages = max_messages
        self.conversation_started = datetime.now()
        self.total_messages = 0
    
    def add_message(self, role: str, content: str, timestamp: Optional[datetime] = None):
        """
        Add a message to conversation memory
        
        Args:
            role: 'user' or 'assistant'
            content: Message content
            timestamp: When the message was sent (defaults to now)
        """
        if timestamp is None:
            timestamp = datetime.now()
        
        message = {
            "role": role,
            "content": content,
            "timestamp": timestamp.isoformat()
        }
        
        self.messages.append(message)
        self.total_messages += 1
        
        # Keep memory within limits
        self._manage_memory()
    
    def _manage_memory(self):
        """Manage memory size by removing old messages if needed"""
        if len(self.messages) > self.max_messages:
            # Always keep the first message if it's a system message
            # Remove older user/assistant messages
            if self.messages[0].get("role") == "system":
                # Keep system message + most recent messages
                system_msg = self.messages[0]
                recent_messages = self.messages[-(self.max_messages-1):]
                self.messages = [system_msg] + recent_messages
            else:
                # No system message, just keep most recent
                self.messages = self.messages[-self.max_messages:]
    
    def get_messages(self) -> List[Dict[str, str]]:
        """Get all messages in memory (without timestamps for LLM)"""
        return [
            {"role": msg["role"], "content": msg["content"]} 
            for msg in self.messages
        ]
    
    def get_messages_with_timestamps(self) -> List[Dict[str, str]]:
        """Get all messages including timestamps"""
        return self.messages.copy()
    
    def get_recent_messages(self, count: int) -> List[Dict[str, str]]:
        """Get the most recent N messages"""
        recent = self.messages[-count:] if count < len(self.messages) else self.messages
        return [
            {"role": msg["role"], "content": msg["content"]} 
            for msg in recent
        ]
    
    def clear_memory(self):
        """Clear all messages from memory"""
        self.messages = []
        self.total_messages = 0
        self.conversation_started = datetime.now()
    
    def get_conversation_summary(self) -> Dict:
        """Get summary information about the conversation"""
        user_messages = sum(1 for msg in self.messages if msg["role"] == "user")
        assistant_messages = sum(1 for msg in self.messages if msg["role"] == "assistant")
        
        return {
            "total_messages": len(self.messages),
            "user_messages": user_messages,
            "assistant_messages": assistant_messages,
            "conversation_started": self.conversation_started.isoformat(),
            "duration_minutes": (datetime.now() - self.conversation_started).total_seconds() / 60
        }
    
    def export_conversation(self) -> str:
        """Export conversation as JSON string"""
        export_data = {
            "conversation_started": self.conversation_started.isoformat(),
            "total_messages": self.total_messages,
            "messages": self.messages
        }
        return json.dumps(export_data, indent=2)
    
    def import_conversation(self, json_data: str):
        """Import conversation from JSON string"""
        try:
            data = json.loads(json_data)
            self.messages = data.get("messages", [])
            self.total_messages = data.get("total_messages", len(self.messages))
            if "conversation_started" in data:
                self.conversation_started = datetime.fromisoformat(data["conversation_started"])
            self._manage_memory()  # Ensure memory limits are respected
            return True
        except Exception as e:
            print(f"Error importing conversation: {e}")
            return False
    
    def get_context_for_llm(self, system_prompt: Optional[str] = None) -> List[Dict[str, str]]:
        """
        Get messages formatted for LLM input
        
        Args:
            system_prompt: Optional system prompt to include
            
        Returns:
            List of messages ready for LLM
        """
        llm_messages = []
        
        # Add system prompt if provided and not already in messages
        if system_prompt and (not self.messages or self.messages[0].get("role") != "system"):
            llm_messages.append({"role": "system", "content": system_prompt})
        
        # Add conversation messages
        llm_messages.extend(self.get_messages())
        
        return llm_messages

class SessionMemoryManager:
    """Manages memory for multiple conversation sessions"""
    
    def __init__(self):
        self.sessions: Dict[str, ConversationMemory] = {}
        self.current_session_id: Optional[str] = None
    
    def create_session(self, session_id: str, max_messages: int = 20) -> ConversationMemory:
        """Create a new conversation session"""
        self.sessions[session_id] = ConversationMemory(max_messages)
        self.current_session_id = session_id
        return self.sessions[session_id]
    
    def get_session(self, session_id: str) -> Optional[ConversationMemory]:
        """Get an existing session"""
        return self.sessions.get(session_id)
    
    def set_current_session(self, session_id: str):
        """Set the current active session"""
        if session_id in self.sessions:
            self.current_session_id = session_id
    
    def get_current_session(self) -> Optional[ConversationMemory]:
        """Get the currently active session"""
        if self.current_session_id:
            return self.sessions.get(self.current_session_id)
        return None
    
    def list_sessions(self) -> List[str]:
        """Get list of all session IDs"""
        return list(self.sessions.keys())
    
    def delete_session(self, session_id: str):
        """Delete a conversation session"""
        if session_id in self.sessions:
            del self.sessions[session_id]
            if self.current_session_id == session_id:
                self.current_session_id = None

# Test the memory system
if __name__ == "__main__":
    # Test basic memory
    memory = ConversationMemory(max_messages=5)
    
    memory.add_message("user", "Hello!")
    memory.add_message("assistant", "Hi there! How can I help you today?")
    memory.add_message("user", "Can you help me with Python?")
    memory.add_message("assistant", "Absolutely! What Python concept would you like to learn about?")
    
    print("Messages in memory:")
    for msg in memory.get_messages():
        print(f"{msg['role']}: {msg['content']}")
    
    print(f"\nConversation summary:")
    print(memory.get_conversation_summary())
    
    # Test memory limits
    print(f"\nTesting memory limits...")
    for i in range(10):
        memory.add_message("user", f"Test message {i}")
    
    print(f"Messages after adding many: {len(memory.get_messages())}")
    
    # Test export
    exported = memory.export_conversation()
    print(f"\nExported conversation length: {len(exported)} characters")

