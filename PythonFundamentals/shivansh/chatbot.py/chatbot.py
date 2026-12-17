import re
from difflib import get_close_matches
RESPONSES = {
    ("hello", "hi", "hey"): "Hello! How can I help you?",
    ("python",): "Python is a prog. language"
}

KEYWORD_TO_REPLY = {
    keyword: reply
    for keywords, reply in RESPONSES.items()
    for keyword in keywords
}

def respond(user_input: str, cutoff: float = 0.2) -> str:
    words = re.findall(r"\w+", user_input.lower()) # [a-zA-Z0-9_]
                    # ["hi" , "there"]
    for word in words:
        # exact match .....pending
        if word in KEYWORD_TO_REPLY:
            return KEYWORD_TO_REPLY[word]
        
        # helo
        matches = get_close_matches(word, KEYWORD_TO_REPLY.keys(), n=1, cutoff=cutoff)
        if matches:
            return KEYWORD_TO_REPLY[matches[0]]
    
    return "Sorry, No lo se!"

#print(respond("Hi There, My name is Python"))

print(respond("helo")) # cutoff = 0.8