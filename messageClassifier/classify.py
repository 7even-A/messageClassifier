goodwords = ["67", "good", "twin", "aidan", "7even"]
badwords = ["lloyd", "jospeh", "89", "homiesexual", "trash"]
message = input("Enter a message:").lower()     

posWordCount = 0
negWordCount = 0

for word in message.split():
    if word in goodwords:
        posWordCount +=1

    elif word in badwords:
        negWordCount +=1

if posWordCount > negWordCount:
    print("this is a positive message")
elif negWordCount > posWordCount:
    print("this is a negative message")
else:
    print("Neutral Message")