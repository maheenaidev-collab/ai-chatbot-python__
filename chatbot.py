"""
AI Chatbot - Smart conversational bot with multiple modes
Author: Maheen | AI & ML Engineer
"""

import json
import re
import os


class SmartChatbot:
    def __init__(self, name="AI Assistant"):
        self.name = name
        self.knowledge_base = {}
        self.conversation_history = []
        self.greetings = ["hello", "hi", "hey", "salam", "assalam"]
        self.farewells = ["bye", "goodbye", "exit", "quit"]
    
    def load_knowledge(self, filepath):
        """Load custom knowledge base from JSON"""
        with open(filepath, "r", encoding="utf-8") as f:
            self.knowledge_base = json.load(f)
        print(f"Loaded {len(self.knowledge_base)} topics!")
    
    def preprocess(self, text):
        """Clean and normalize user input"""
        text = text.lower().strip()
        text = re.sub(r"[^\w\s]", "", text)
        return text
    
    def find_best_match(self, user_input):
        """Find the best matching response from knowledge base"""
        processed = self.preprocess(user_input)
        
        best_match = None
        best_score = 0
        
        for key, value in self.knowledge_base.items():
            keywords = key.lower().split(",")
            score = sum(1 for kw in keywords if kw.strip() in processed)
            if score > best_score:
                best_score = score
                best_match = value
        
        return best_match
    
    def get_response(self, user_input):
        """Generate response based on user input"""
        processed = self.preprocess(user_input)
        
        # Check greetings
        if any(g in processed for g in self.greetings):
            return f"Hello! I'm {self.name}. How can I help you today?"
        
        # Check farewells
        if any(f in processed for f in self.farewells):
            return "Goodbye! Have a great day! 👋"
        
        # Search knowledge base
        if self.knowledge_base:
            match = self.find_best_match(user_input)
            if match:
                return match
        
        return "I'm not sure about that. Could you rephrase or ask something else?"
    
    def chat(self):
        """Start interactive chat session"""
        print(f"\n{'='*50}")
        print(f"  {self.name} is online! Type 'quit' to exit")
        print(f"{'='*50}\n")
        
        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            
            self.conversation_history.append({"role": "user", "message": user_input})
            
            if self.preprocess(user_input) in self.farewells:
                print(f"{self.name}: Goodbye! 👋")
                break
            
            response = self.get_response(user_input)
            self.conversation_history.append({"role": "bot", "message": response})
            print(f"{self.name}: {response}")
    
    def save_history(self, filepath="chat_history.json"):
        """Save conversation history"""
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.conversation_history, f, indent=2)
        print(f"History saved to {filepath}")


if __name__ == "__main__":
    bot = SmartChatbot("Maheen's AI Bot")
    
    if os.path.exists("knowledge_base.json"):
        bot.load_knowledge("knowledge_base.json")
    
    bot.chat()
