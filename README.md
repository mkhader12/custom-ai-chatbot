# 🤖 Custom AI Chatbot with Personalities

A sophisticated AI chatbot system built with **advanced prompt engineering** and **conversation memory**. Features specialized AI personalities that provide expert assistance in different domains, all running locally with **free Ollama models**.

![Demo](https://img.shields.io/badge/Status-Working-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![License](https://img.shields.io/badge/License-MIT-green)

## 🌟 Features

### 🎭 AI Personalities
- **🧑‍💻 Coding Tutor**: Expert programming instructor with debugging help, best practices, and concept explanations
- **🔮 Extensible Design**: Easy to add new personalities (Creative Writer, Business Advisor, etc.)

### 🧠 Advanced AI Engineering
- **System Prompt Design**: Sophisticated personality prompts with behavioral guidelines
- **Conversation Memory**: Maintains context across messages with intelligent memory management
- **Dynamic Context**: Adjusts conversation context based on memory limits and token constraints

### 🚀 Technical Features
- **Multi-Model Support**: Switch between different Ollama models in real-time
- **Memory Management**: Configurable conversation history with automatic cleanup
- **Export/Import**: Save conversations as JSON for later analysis
- **Real-time Model Switching**: Change AI models without losing conversation context
- **Error Handling**: Graceful fallbacks and user-friendly error messages

### 💻 User Experience
- **Interactive Interface**: Clean Streamlit UI with real-time responses
- **Conversation Starters**: Pre-built questions to demonstrate personality capabilities
- **Usage Metrics**: Track message counts, conversation duration, and memory usage
- **Responsive Design**: Works seamlessly on desktop and mobile

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Personality   │    │   Memory         │    │   LLM Provider  │
│   System        ├───►│   Management     ├───►│   (Ollama)      │
│                 │    │                  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
        ▲                         ▲                       ▲
        │                         │                       │
   ┌────────────┐          ┌─────────────┐         ┌─────────────┐
   │ System     │          │ Context     │         │ Model       │
   │ Prompts    │          │ Window      │         │ Selection   │
   │ Templates  │          │ Management  │         │ & Switching │
   └────────────┘          └─────────────┘         └─────────────┘
```

### Core Components

- **🎭 Personality System** (`personality.py`): Manages AI personalities with specialized system prompts
- **💭 Memory Management** (`memory.py`): Handles conversation history and context window optimization
- **🤖 LLM Provider** (`llm_provider.py`): Interfaces with Ollama for local AI model interaction
- **🖥️ Streamlit UI** (`app.py`): Interactive web interface with real-time chat

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **Ollama** installed and running
- At least one Ollama model (e.g., `llama3.2`)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/custom-ai-chatbot.git
   cd custom-ai-chatbot
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Ollama (if not already running):**
   ```bash
   ollama serve
   ```

5. **Install an AI model:**
   ```bash
   ollama pull llama3.2
   ```

6. **Run the application:**
   ```bash
   streamlit run app.py
   ```

7. **Open your browser** and go to `http://localhost:8501`

## 📖 Usage Guide

### Getting Started

1. **Choose a Personality**: Select "🧑‍💻 Coding Tutor" from the sidebar
2. **Start Chatting**: Use conversation starters or type your own questions
3. **Explore Features**: Try different models, export conversations, adjust memory settings

### Coding Tutor Examples

**Debugging Help:**
```
User: I'm getting a "list index out of range" error in Python
AI: That error occurs when you try to access a list position that doesn't exist...
```

**Concept Explanation:**
```
User: What's the difference between a function and a method?
AI: Great question! A function is standalone code you call directly, while a method belongs to an object...
```

**Best Practices:**
```
User: How should I structure a large Python project?
AI: For larger projects, I recommend following these organizational principles...
```

### Advanced Features

- **Model Switching**: Change AI models mid-conversation in the sidebar
- **Memory Control**: Adjust conversation memory limit (5-50 messages)
- **Export Chats**: Download conversations as JSON files
- **Conversation Metrics**: Track usage statistics and duration

## 🎭 Creating New Personalities

The system is designed for easy personality expansion:

```python
class BusinessAdvisorPersonality:
    def __init__(self):
        self.name = "💼 Business Advisor"
        self.description = "Strategic business consultation and startup guidance"
        self.system_prompt = """You are an expert business advisor and startup mentor..."""
        self.conversation_starters = [
            "How do I validate my business idea?",
            "What should I include in my MVP?",
            # ... more starters
        ]
```

Add to `PersonalityManager` and you're ready to go!

## 🔧 Configuration

### Memory Settings
- **Max Messages**: 5-50 (default: 20)
- **Auto-cleanup**: Maintains system prompts while removing old messages
- **Context Window**: Intelligent management for different model limits

### Model Options
Compatible with any Ollama model:
- `llama3.2` - Balanced performance and speed
- `llama3.2:1b` - Faster responses, smaller model
- `codellama` - Specialized for coding tasks
- `mistral` - Alternative high-quality model

### Export Formats
- **JSON**: Complete conversation with timestamps and metadata
- **Structured**: Easy to parse programmatically

## 🛠️ Development

### Project Structure
```
custom-ai-chatbot/
├── app.py                 # Main Streamlit application
├── llm_provider.py        # Ollama integration layer
├── personality.py         # AI personality definitions
├── memory.py             # Conversation memory management
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

### Key Classes

- **`OllamaProvider`**: Handles communication with Ollama API
- **`CodingTutorPersonality`**: Defines the coding tutor's behavior and prompts
- **`ConversationMemory`**: Manages conversation history and context
- **`PersonalityManager`**: Orchestrates multiple personalities

### Adding Features

The modular architecture makes it easy to extend:

1. **New Personalities**: Add to `personality.py`
2. **New LLM Providers**: Implement the provider interface
3. **Enhanced Memory**: Extend `ConversationMemory` class
4. **UI Improvements**: Modify `app.py` Streamlit components

## 🔍 Technical Deep Dive

### Prompt Engineering

The system uses sophisticated prompt engineering techniques:

**System Prompts**: Define AI behavior and expertise
```python
system_prompt = """You are an expert coding tutor and software engineering mentor.
Your role is to:
🎯 Help users learn programming concepts clearly
👨‍🏫 Use patient, encouraging teaching style
💻 Provide working code examples with explanations
..."""
```

**Few-Shot Learning**: Examples teach the AI expected response patterns
**Dynamic Context**: Adjusts prompts based on conversation history

### Memory Management

**Smart Cleanup**: Preserves important context while staying within limits
```python
if len(self.messages) > self.max_messages:
    # Keep system message + most recent messages
    system_msg = self.messages[0]
    recent_messages = self.messages[-(self.max_messages-1):]
    self.messages = [system_msg] + recent_messages
```

**Context Window Optimization**: Manages token limits across different models

### Error Handling

**Graceful Degradation**: Continues working even when Ollama is unavailable
**User-Friendly Messages**: Clear error explanations with solutions
**Automatic Recovery**: Retries and fallbacks for robust operation

## 🐛 Troubleshooting

### Common Issues

**"Ollama not available"**
```bash
# Start Ollama service
ollama serve

# Verify it's running
ollama list
```

**"No models found"**
```bash
# Install a model
ollama pull llama3.2

# List installed models
ollama list
```

**Slow responses**
- Try smaller models: `ollama pull llama3.2:1b`
- Reduce memory limit in sidebar
- Close other resource-intensive applications

**Memory issues**
- Lower max messages setting
- Clear conversation history
- Export conversations before clearing

### Performance Tips

- **Model Selection**: Smaller models (1b, 3b) are faster but less capable
- **Memory Management**: Keep memory limit reasonable (10-20 messages)
- **System Resources**: Ensure adequate RAM for chosen model size

## 📊 Comparison with Other Solutions

| Feature | This Project | ChatGPT | Claude | Local Alternatives |
|---------|-------------|---------|--------|-------------------|
| **Cost** | Free | $20/month | $20/month | Free |
| **Privacy** | 100% Local | Cloud | Cloud | Local |
| **Customization** | Full Control | Limited | Limited | Varies |
| **Personalities** | Unlimited | Fixed | Fixed | Limited |
| **Memory** | Configurable | Fixed | Fixed | Basic |
| **Offline** | ✅ Yes | ❌ No | ❌ No | ✅ Yes |

## 🚀 Future Enhancements

### Planned Features
- [ ] **Voice Interface** - Speech-to-text and text-to-speech
- [ ] **Multi-Modal Support** - Image understanding and generation
- [ ] **Plugin System** - Extensible functionality modules
- [ ] **Advanced Memory** - Long-term memory with embeddings
- [ ] **Collaboration Features** - Multi-user conversations
- [ ] **Analytics Dashboard** - Usage statistics and insights

### Additional Personalities
- [ ] **Creative Writer** - Story writing, poetry, creative assistance
- [ ] **Business Advisor** - Startup guidance, market analysis
- [ ] **Language Tutor** - Multi-language learning support
- [ ] **Research Assistant** - Academic research and analysis
- [ ] **Debug Specialist** - Advanced code debugging and optimization

### Integration Possibilities
- [ ] **VS Code Extension** - Code assistance directly in editor
- [ ] **Slack Bot** - Team chat integration
- [ ] **API Server** - RESTful API for external applications
- [ ] **Mobile App** - Native iOS/Android applications

## 🤝 Contributing

Contributions are welcome! This project is perfect for learning advanced AI engineering concepts.

### How to Contribute

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-personality`)
3. **Add your improvements**
4. **Test thoroughly**
5. **Submit a pull request**

### Contribution Ideas

- **New Personalities**: Create specialized AI assistants
- **UI Improvements**: Enhance the Streamlit interface
- **Performance Optimizations**: Improve response times
- **Documentation**: Add tutorials and examples
- **Testing**: Add comprehensive test coverage

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ollama Team** for providing excellent local AI infrastructure
- **Streamlit** for the intuitive web framework
- **Anthropic & OpenAI** for advancing conversational AI research
- **Open Source Community** for inspiration and best practices

## 📞 Support

If you encounter issues or have questions:

1. **Check the troubleshooting section** above
2. **Search existing issues** in the GitHub repository
3. **Create a new issue** with detailed description
4. **Join discussions** in the repository

## ⭐ Show Your Support

If this project helped you learn AI engineering concepts or build something cool:

- **Give it a star** ⭐ on GitHub
- **Share it** with other developers
- **Contribute** new personalities or features
- **Fork it** and build your own version

---

**Built with ❤️ using completely free and open-source tools**

*Demonstrating advanced AI engineering, prompt design, and conversation management*

