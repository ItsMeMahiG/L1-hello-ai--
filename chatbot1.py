print("hello!! i am an ai chatbot. What's your name?")
name=input()
print(f"nice to meet you {name}!!")
print("how are you feeling today? (good/bad)")
mood=input().lower()
if mood=="good":
    print("im glad to hear that!!")
elif mood=="bad":
    print ("im sorry to hear that")
else:
    print("i see.Sometimes its hard to put feelings into words.")

print("what is your fav food?")
food=input().lower()
print(f"{food} sounds very tasty!!")

print("what is your spice tolerance? (high/medium/low)")
taste=input().lower()
if taste=="high":
    print("i think u should try Nigerian, Thai, and Indian food!!")
elif taste=="low":
    print ("u should try japanese and nordic food!!")
else:
    print("i see you can try many different foods and find out if u like spicy food or not!!")
print(f"it was nice chatting with you {name} !!")