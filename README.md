# 🤖 Simple AI Agent with Python

A beginner-friendly conversational AI agent built with Python and Google's Gemini API.

## ✨ Features

- 💬 Interactive chat interface
- 🧠 Powered by Gemini 2.0 Flash
- 🆓 Completely free to use
- 📝 Maintains conversation context
- ⚡ Fast responses

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Google API key (free)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/simple-ai-agent.git
cd simple-ai-agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Get your free API key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy your API key

4. **Create `.env` file**
   - Create a file named `.env` in the project root
   - Add your API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the agent**
```bash
python agent.py
```

## 💬 Usage

Once the agent starts, you can chat with it naturally:

```
You: Hello, how are you?
🤖 Agent: I am doing well, thank you for asking! How are you today?

You: Write a Python function to add two numbers
🤖 Agent: Here's a simple function...

You: quit
👋 Goodbye!
```

## 📁 Project Structure

```
simple-ai-agent/
│
├── agent.py              # Main agent code
├── check_models.py       # Script to check available models
├── .env                  # API key (not tracked by git)
├── .gitignore           # Git ignore file
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🛠️ Tech Stack

- **Python 3.7+**
- **google-generativeai** - Gemini API client
- **python-dotenv** - Environment variable management

## 🔧 Troubleshooting

### "No API key found"
- Make sure `.env` file exists in the project root
- Check that the API key is correctly formatted: `GEMINI_API_KEY=your_key`
- No spaces around the `=` sign

### "Model not found"
- Run `python check_models.py` to see available models
- Update the model name in `agent.py` if needed

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)

## ⭐ Show your support

Give a ⭐️ if this project helped you!