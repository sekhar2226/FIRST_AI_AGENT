# Simple AI Agent with Python - Beginner Guide
# This agent uses Google's Gemini API (free tier)

"""
WINDOWS SETUP GUIDE

STEP 1: INSTALL REQUIRED PACKAGES
Press Win + R, type 'cmd', press Enter
Then run:
pip install google-generativeai python-dotenv

STEP 2: GET FREE API KEY
1. Go to https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy your API key

STEP 3: CREATE .env FILE
In the same folder as this script, create a file named '.env' (no extension)
Use Notepad: Save As → File name: .env → Save as type: All Files
Content:
GEMINI_API_KEY=your_api_key_here

STEP 4: RUN THIS SCRIPT
In Command Prompt:
python agent.py
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

class SimpleAIAgent:
    def __init__(self):
        """Initialize the AI agent"""
        # Load API key from .env file
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key:
            print("⚠️ No API key found! Please add GEMINI_API_KEY to .env file")
            return
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        # Using Gemini 2.0 Flash - fast and reliable
        self.model = genai.GenerativeModel('models/gemini-2.0-flash')
        self.chat = self.model.start_chat(history=[])
        
        print("✅ AI Agent initialized successfully!")
        print("=" * 50)
    
    def ask(self, question):
        """Send a question to the AI agent"""
        try:
            response = self.chat.send_message(question)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"
    
    def run(self):
        """Run the interactive chat loop"""
        print("🤖 AI Agent Ready!")
        print("Type 'quit' or 'exit' to stop")
        print("=" * 50)
        
        while True:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Get AI response
            print("\n🤖 Agent: ", end="")
            response = self.ask(user_input)
            print(response)

# STEP 5: RUN THE AGENT
if __name__ == "__main__":
    agent = SimpleAIAgent()
    agent.run()
