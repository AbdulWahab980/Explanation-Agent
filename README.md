# 🎓 Educational AI Agent

An intelligent educational assistant that uses OpenAI's ChatGPT API to provide clear, comprehensive explanations on any topic. Perfect for students, educators, and curious minds who want to learn about anything!

## ✨ Features

- **Universal Explanations**: Ask about any topic and get detailed, educational explanations
- **Conversation Memory**: Maintains context throughout your learning session
- **Save & Load Conversations**: Keep track of your learning sessions
- **Interactive CLI**: Easy-to-use command-line interface
- **Customizable**: Adjust AI model and parameters to your needs
- **Educational Focus**: Specifically designed for learning with clear, structured explanations

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone or download this project**
   ```bash
   # If you have git
   git clone <repository-url>
   cd educational-ai-agent
   
   # Or simply download the files to a folder
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   
   **Option A: Environment Variable (Recommended)**
   ```bash
   # Windows
   set OPENAI_API_KEY=your_api_key_here
   
   # Linux/Mac
   export OPENAI_API_KEY=your_api_key_here
   ```
   
   **Option B: Using .env file**
   ```bash
   # Copy the example file
   copy .env.example .env
   
   # Edit .env file and add your API key
   # OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Run the agent**
   ```bash
   python explanation.py
   ```

## 💡 Usage

### Basic Usage

1. Run the program: `python explanation.py`
2. Enter any topic or question you want explained
3. Get detailed, educational explanations instantly!

### Example Interactions

```
🤔 What would you like me to explain? quantum physics

🤖 Let me explain that for you...

📚 Quantum physics is the branch of physics that studies matter and energy at the smallest scales...
```

```
🤔 What would you like me to explain? how does photosynthesis work?

🤖 Let me explain that for you...

📚 Photosynthesis is the process by which plants convert light energy into chemical energy...
```

### Available Commands

- **Regular topics**: Just type any topic or question
- **`quit`** or **`exit`**: Exit the program
- **`clear`**: Clear conversation history
- **`save`**: Save current conversation to a file
- **`load`**: Load a previous conversation

### Advanced Usage

You can also use the `EducationalAIAgent` class in your own Python scripts:

```python
from explanation import EducationalAIAgent

# Initialize the agent
agent = EducationalAIAgent()

# Get an explanation
explanation = agent.get_explanation("What is machine learning?")
print(explanation)

# Clear history if needed
agent.clear_history()
```

## ⚙️ Configuration

### API Key Setup

The agent looks for your OpenAI API key in this order:
1. Directly passed to the constructor
2. `OPENAI_API_KEY` environment variable
3. `.env` file in the same directory

### Model Configuration

By default, the agent uses `gpt-3.5-turbo`. You can modify this in the code:

```python
# In the get_explanation method, change:
model="gpt-3.5-turbo"  # to
model="gpt-4"  # for better responses (costs more)
```

### Customizing the AI Behavior

You can modify the `system_prompt` in the `EducationalAIAgent` class to change how the AI responds:

```python
self.system_prompt = """Your custom instructions here..."""
```

## 📁 Project Structure

```
educational-ai-agent/
├── explanation.py          # Main application file
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment file
├── README.md              # This file
└── conversation_history.json  # Saved conversations (created when you save)
```

## 🔧 Troubleshooting

### Common Issues

**"OpenAI API key is required" Error**
- Make sure you've set the `OPENAI_API_KEY` environment variable
- Or create a `.env` file with your API key
- Verify your API key is valid and has credits

**Import Errors**
- Run `pip install -r requirements.txt` to install dependencies
- Make sure you're using Python 3.7+

**API Errors**
- Check your internet connection
- Verify your OpenAI API key is valid and has available credits
- Try using `gpt-3.5-turbo` instead of `gpt-4` if you're getting model access errors

### Getting Help

If you encounter issues:
1. Check that all dependencies are installed
2. Verify your API key is set correctly
3. Make sure you have internet connectivity
4. Check the OpenAI API status page

## 💰 Cost Considerations

- **GPT-3.5-turbo**: Very cost-effective, great for most educational needs
- **GPT-4**: More expensive but provides higher quality explanations
- The agent limits responses to 1500 tokens to control costs
- Conversation history is kept to the last 20 messages to manage API costs

## 🎯 Educational Use Cases

Perfect for:
- **Students**: Get explanations on homework topics
- **Teachers**: Prepare lesson explanations
- **Curious Learners**: Explore new subjects
- **Research**: Get quick overviews of complex topics
- **Study Groups**: Generate discussion points

## 🔒 Privacy & Security

- Your conversations are only stored locally (when you save them)
- API calls go directly to OpenAI
- No data is stored on external servers
- Keep your API key secure and don't share it

## 📝 License

This project is open source. Feel free to modify and distribute as needed.

## 🤝 Contributing

Feel free to:
- Add new features
- Improve the user interface
- Enhance the educational prompts
- Fix bugs or issues

---

**Happy Learning! 🎓**
