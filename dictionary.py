dict_item = {"Zenith": 18, "Deepson": 17, "Mission": 25}
for user, count in dict_item.items():
    if count < 18:
        print(f"{user} is still a Minor LOL GROW UP.")
    elif count >= 18 and user == "Mission":
        print(f"{user} MUST be arrested.")
    else:
        print(f"{user} is arrestable.")