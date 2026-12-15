from textblob import TextBlob

intents = {
    "hours":{
        "keywords":["hours","open","close"],
        "response":"We are open from 9 AM to 5 PM Monday to Friday."
    },
    "returns":{
        "keywords":["refund","moneyback","return","money back"],
        "response":"I'd be happy to help you with the return process, Let me transfer you to a live agent."
    }
}

def get_response(message):
    # Convert the message to lowercase for consistent keyword matching
    message = message.lower()
    for intent_data in intents.values():
        for word in intent_data["keywords"]:
             if word in message:
                return intent_data["response"]
    
    # Analyze the sentiment of the message using TextBlob
    sentiment = TextBlob(message).sentiment.polarity
    # Text blob gives us score b/w -1 & +1, -ve is unhappy, + is happy 0 is neutral
    
    # Return a response based on the sentiment score
    if sentiment>0:
         return "That's so great to hear!"
    if sentiment<0:
         return "I'm sorry to hear that, how can I help?"
    if sentiment==0:
         return "I see, can you tell me more about that?"
    
def chat():
    print("Chatbot: Hi, how can I help you today")
    # Continuously prompt the user for input until they choose to exit
    while True:
         user_message = input("You: ").strip().lower()
         if user_message in ["exit", "quit", "bye"]:
            break
         
         print(f'\nChatbot: {get_response(user_message)}')
   # here bot enters the loop and starts answering until user types exit, quit or bye

    # Thank the user for chatting when they exit
    print("Chatbot: Thank you for chatting, have a great day")


if __name__ == "__main__":
    chat()  # Start the chat when the script is executed
