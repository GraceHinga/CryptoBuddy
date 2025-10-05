# CryptoBuddy - Rule-Based Cryptocurrency Investment Advisor
# My First AI-Powered Financial Sidekick!

class CryptoBuddy:
    def __init__(self):
        self.name = "CryptoBuddy"
        self.greeting = "Hey there! 👋 Ready to find you some green and growing crypto! 🌱🚀"
        self.disclaimer = "⚠️  Disclaimer: Crypto is risky—always do your own research! This is for educational purposes only."
        
        # Predefined cryptocurrency database
        self.crypto_db = {
            "Bitcoin": {
                "price_trend": "rising",
                "market_cap": "high",
                "energy_use": "high",
                "sustainability_score": 3/10,
                "risk_level": "high"
            },
            "Ethereum": {
                "price_trend": "stable",
                "market_cap": "high",
                "energy_use": "medium",
                "sustainability_score": 6/10,
                "risk_level": "medium"
            },
            "Cardano": {
                "price_trend": "rising",
                "market_cap": "medium",
                "energy_use": "low",
                "sustainability_score": 8/10,
                "risk_level": "medium"
            },
            "Solana": {
                "price_trend": "rising",
                "market_cap": "medium",
                "energy_use": "low",
                "sustainability_score": 7/10,
                "risk_level": "medium"
            },
            "Algorand": {
                "price_trend": "stable",
                "market_cap": "low",
                "energy_use": "low",
                "sustainability_score": 9/10,
                "risk_level": "low"
            }
        }
    
    def start_chat(self):
        """Start the conversation with the user"""
        print(f"🤖: {self.greeting}")
        print(f"📢: {self.disclaimer}")
        print("\nI can help you with:")
        print("• Trending cryptocurrencies 📈")
        print("• Sustainable/eco-friendly coins 🌱")
        print("• Profitability analysis 💰")
        print("• Risk assessment ⚠️")
        print("• General crypto info ℹ️")
        print("Type 'quit' to exit anytime.\n")
        
        self.handle_conversation()
    
    def handle_conversation(self):
        """Main conversation loop"""
        while True:
            user_input = input("You: ").lower().strip()
            
            if user_input in ['quit', 'exit', 'bye']:
                print(f"🤖: Thanks for chatting! Remember: {self.disclaimer}")
                break
            elif not user_input:
                continue
            else:
                response = self.analyze_query(user_input)
                print(f"🤖: {response}")
    
    def analyze_query(self, query):
        """Analyze user query and provide appropriate response"""
        query = query.lower()
        
        # Greeting responses
        if any(word in query for word in ['hi', 'hello', 'hey', 'hola']):
            return "Hey! Ready to explore some crypto opportunities? 🚀"
        
        # Help request
        if 'help' in query:
            return "I can help you find trending cryptos, sustainable coins, or analyze profitability! Just ask me things like 'which crypto is trending?' or 'what's the most sustainable coin?'"
        
        # Trending/Profitability analysis
        if any(word in query for word in ['trend', 'profit', 'grow', 'rising', 'bullish']):
            return self.analyze_profitability()
        
        # Sustainability analysis
        if any(word in query for word in ['sustainable', 'eco', 'green', 'environment', 'energy']):
            return self.analyze_sustainability()
        
        # Risk analysis
        if any(word in query for word in ['risk', 'safe', 'danger', 'volatile']):
            return self.analyze_risk()
        
        # Specific coin information
        for coin in self.crypto_db:
            if coin.lower() in query:
                return self.get_coin_info(coin)
        
        # Long-term investment advice
        if any(word in query for word in ['long term', 'long-term', 'future', 'hold']):
            return self.long_term_advice()
        
        # General investment advice
        if any(word in query for word in ['invest', 'buy', 'purchase', 'should i']):
            return self.general_advice()
        
        # Default response for unrecognized queries
        return "I'm not sure I understand! Try asking about trending cryptos, sustainable coins, or specific cryptocurrencies like Bitcoin or Cardano. Type 'help' for suggestions!"
    
    def analyze_profitability(self):
        """Analyze and recommend based on profitability"""
        profitable_coins = []
        
        for coin, data in self.crypto_db.items():
            if data["price_trend"] == "rising" and data["market_cap"] in ["high", "medium"]:
                profitable_coins.append((coin, data))
        
        if profitable_coins:
            # Sort by market cap (high first) and sustainability
            profitable_coins.sort(key=lambda x: (1 if x[1]["market_cap"] == "high" else 0, 
                                               x[1]["sustainability_score"]), 
                                reverse=True)
            
            best_coin = profitable_coins[0]
            coin_name = best_coin[0]
            data = best_coin[1]
            
            return f"📈 For profitability, consider {coin_name}! It's trending 📈 with a {data['market_cap']} market cap and sustainability score of {data['sustainability_score']*10}/10. Great potential! 🚀"
        
        return "Hmm, most major coins seem stable right now. Consider sustainable options for long-term growth! 🌱"
    
    def analyze_sustainability(self):
        """Analyze and recommend based on sustainability"""
        sustainable_coins = []
        
        for coin, data in self.crypto_db.items():
            if data["sustainability_score"] >= 0.7 and data["energy_use"] == "low":
                sustainable_coins.append((coin, data))
        
        if sustainable_coins:
            sustainable_coins.sort(key=lambda x: x[1]["sustainability_score"], reverse=True)
            
            best_coin = sustainable_coins[0]
            coin_name = best_coin[0]
            data = best_coin[1]
            
            emoji = "🌱" if data["sustainability_score"] >= 0.8 else "✅"
            return f"{emoji} For sustainability, {coin_name} is excellent! Sustainability score: {data['sustainability_score']*10}/10, Energy use: {data['energy_use']}. Green investing! ♻️"
        
        return "Most sustainable options are smaller cap coins. Consider Algorand or Cardano for eco-friendly options!"
    
    def analyze_risk(self):
        """Provide risk analysis"""
        low_risk_coins = [coin for coin, data in self.crypto_db.items() 
                         if data["risk_level"] == "low"]
        high_risk_coins = [coin for coin, data in self.crypto_db.items() 
                          if data["risk_level"] == "high"]
        
        response = "⚖️ Risk Assessment:\n"
        response += f"• Lower risk: {', '.join(low_risk_coins) if low_risk_coins else 'Limited options'}\n"
        response += f"• Higher risk: {', '.join(high_risk_coins) if high_risk_coins else 'Be cautious!'}\n"
        response += "Remember: Higher risk can mean higher rewards, but also bigger losses! 📉"
        
        return response
    
    def get_coin_info(self, coin_name):
        """Get detailed information about a specific coin"""
        if coin_name in self.crypto_db:
            data = self.crypto_db[coin_name]
            info = f"📊 {coin_name} Analysis:\n"
            info += f"• Price Trend: {data['price_trend'].title()} 📈\n"
            info += f"• Market Cap: {data['market_cap'].title()} 💼\n"
            info += f"• Energy Use: {data['energy_use'].title()} ⚡\n"
            info += f"• Sustainability: {data['sustainability_score']*10}/10 🌱\n"
            info += f"• Risk Level: {data['risk_level'].title()} ⚠️"
            return info
        return f"Sorry, I don't have data on {coin_name} in my database. Try Bitcoin, Ethereum, or Cardano!"
    
    def long_term_advice(self):
        """Provide long-term investment advice"""
        # Balance between sustainability and solid fundamentals
        best_long_term = []
        
        for coin, data in self.crypto_db.items():
            if (data["sustainability_score"] >= 0.6 and 
                data["market_cap"] in ["high", "medium"] and
                data["risk_level"] != "high"):
                best_long_term.append((coin, data))
        
        if best_long_term:
            best_long_term.sort(key=lambda x: x[1]["sustainability_score"], reverse=True)
            coin_name = best_long_term[0][0]
            data = best_long_term[0][1]
            
            return f"⏳ For long-term holding, {coin_name} looks promising! Good sustainability ({data['sustainability_score']*10}/10) with solid fundamentals. Perfect for the future! 🔮"
        
        return "For long-term, focus on established coins with good sustainability profiles like Ethereum or Cardano!"
    
    def general_advice(self):
        """Provide general investment advice"""
        return "Here's my approach: 📊\n" \
               "• For short-term gains: Look at trending coins 📈\n" \
               "• For long-term growth: Focus on sustainable projects 🌱\n" \
               "• Always diversify your portfolio! 🎯\n" \
               "• Never invest more than you can afford to lose! 💸\n" \
               f"{self.disclaimer}"

# Main program execution
if __name__ == "__main__":
    print("=" * 50)
    print("🤖 CRYPTOBUDDY - AI Financial Sidekick 🤖")
    print("=" * 50)
    
    # Create and start the chatbot
    bot = CryptoBuddy()
    bot.start_chat()