def getOptions(cworld):
    options = ["quit"]
    for direction in cworld["map"][cworld["player"]["location"]]["next"]:
        try:
            options.append(direction)
        except KeyError:
            pass
    try:
        if cworld["map"][cworld["player"]["location"]]["item"]:
            options.append("take item")
    except KeyError:
        pass
    return options


def update(cworld, command):
    if cworld["player"]["location"] == "right-blank-3":
        if command == "up":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["up"]
        elif command == "right":
            if "key 1" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
            else:
                print("the door is locked")
                return "retry"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif cworld["player"]["location"] == "up-blank-3":
        if command == "left":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["left"]
        elif command == "right":
            if "key 2" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
            else:
                print("the door is locked")
                return "retry"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif cworld["player"]["location"] == "up-dash-check":
        if command == "down":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["down"]
        elif command == "up":
            if "dash" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["up"]
            else:
                print("you can't get over the gap")
                return "retry"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif cworld["player"]["location"] == "wings-check":
        if command == "right":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
        elif command == "left":
            if "wings" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["left"]
            else:
                print("you can't get over the wall")
                return "retry"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif cworld["player"]["location"] == "mirrorwalk-check-1":
        if command == "up":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["up"]
        elif command == "inspect mirror":
            if "mirrorwalk" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["inspect mirror"]
            else:
                print("its a mirror")
                return "retry"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif command == "up":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "down":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "left":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "right":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "inspect mirror":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "top":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "bottom":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "go up":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
    elif command == "take item":
        try:
            cworld["player"]["inventory"].append(cworld["map"][cworld["player"]["location"]]["item"])
        except KeyError:
            print("invalid option")
            return "retry"
    elif command == "quit":
        cworld["status"] = "quitting"
    else:
        print("invalid option")
        return "retry"
    if cworld["player"]["location"] == "surface":
        cworld["status"] = "won"
    return cworld
