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
    # if command == "win":
    #     cworld["status"] = "won"
    #     return cworld
    if cworld["player"]["location"] == "right-blank-3":
        if command == "up":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["up"]
        elif command == "right":
            if "key 1" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
            else:
                if cworld["player"]["door-tries"]["rb3"] == 0:
                    print("the door is locked")
                    cworld["player"]["door-tries"]["rb3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["rb3"] == 1:
                    print("the door is still locked")
                    cworld["player"]["door-tries"]["rb3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["rb3"] == 2:
                    print("i said its still locked")
                    cworld["player"]["door-tries"]["rb3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["rb3"] == 3:
                    print("okay okay fine. you kick the door open. geez.")
                    cworld["player"]["door-tries"]["rb3"] += 1
                    cworld["player"]["door-tries"]["kicked-in"] += 1
                    cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
                elif cworld["player"]["door-tries"]["rb3"] == 4:
                    cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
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
                if cworld["player"]["door-tries"]["ub3"] == 0:
                    print("the door is locked")
                    cworld["player"]["door-tries"]["ub3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["ub3"] == 1:
                    print("the door is still locked")
                    cworld["player"]["door-tries"]["ub3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["ub3"] == 2:
                    print("i said its still locked")
                    cworld["player"]["door-tries"]["ub3"] += 1
                    return "retry"
                elif cworld["player"]["door-tries"]["ub3"] == 3:
                    print("okay okay fine. you kick the door open. geez.")
                    cworld["player"]["door-tries"]["ub3"] += 1
                    cworld["player"]["door-tries"]["kicked-in"] += 1
                    cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
                elif cworld["player"]["door-tries"]["ub3"] == 4:
                    cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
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
                if cworld["player"]["gap-tries"]["udc"] == 0:
                    print("you can't get over the gap")
                    cworld["player"]["gap-tries"]["udc"] += 1
                    return "retry"
                elif cworld["player"]["gap-tries"]["udc"] == 1:
                    print("you jump in the gap and die\ni told you it was too wide")
                    cworld["status"] = "lose"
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
    elif cworld["player"]["location"] == "left-dash-check":
        if command == "right":
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["right"]
        elif command == "left":
            if "dash" in cworld["player"]["inventory"]:
                cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"]["left"]
            else:
                if cworld["player"]["gap-tries"]["ldc"] == 0:
                    print("you can't get over the gap")
                    cworld["player"]["gap-tries"]["ldc"] += 1
                    return "retry"
                elif cworld["player"]["gap-tries"]["ldc"] == 1:
                    print("you jump in the gap and die\ni told you it was too wide")
                    cworld["status"] = "lose"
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
                if cworld["player"]["mirror-tries"] == 0:
                    print("its a mirror")
                    cworld["player"]["mirror-tries"] += 1
                    return "retry"
                elif cworld["player"]["mirror-tries"] == 1:
                    print("be careful, you might break it")
                    cworld["player"]["mirror-tries"] += 1
                    return "retry"
                elif cworld["player"]["mirror-tries"] == 2:
                    print("you broke the mirror\nyou needed that mirror")
                    cworld["status"] = "lose"
        elif command == "quit":
            cworld["status"] = "quitting"
        else:
            print("invalid option")
            return "retry"
    elif command == "up" or command == "down" or command == "left" or command == "right" or command == "inspect mirror" or command == "top" or command == "bottom" or command == "go up":
        if command in cworld["map"][cworld["player"]["location"]]["next"]:
            cworld["player"]["location"] = cworld["map"][cworld["player"]["location"]]["next"][command]
        else:
            print("invalid option")
            return "retry"
    elif command == "take item":
        try:
            cworld["player"]["inventory"].append(cworld["map"][cworld["player"]["location"]]["item"])
            cworld["map"][cworld["player"]["location"]]["item"] = ""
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
    cworld["inputs"] += 1
    return cworld
