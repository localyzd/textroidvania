def start():
    gamemode = input("normal or hardcore?\n")
    print("\nTEXTROIDVANIA")
    print("")


def createWorld():
    world = {
        "status": 'playing',
        "inventory": [],
        "checks": [],
        "room": {
            "location": "start",
            "about": "",
            "items": [],
            "next": {
                "up": "",
                "down": "",
                "left": "",
                "right": ""
            },
            
        }
    }