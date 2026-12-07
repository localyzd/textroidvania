import re

import world
import option


def render(cworld):
    if cworld["player"]["inventory"]:
        print("\n\ninventory:")
        for item in cworld["player"]["inventory"]:
            print(item)
    print(f"\n{cworld["map"][cworld["player"]["location"]]["about"]}")
    print(f"options: {re.sub("'", " ", str(option.getOptions(cworld)))}")


def renderEnd(cworld):
    if cworld["status"] == "playing":
        return ""
    elif cworld["status"] == "won":
        win = f"you won the game! ({cworld["inputs"]} inputs)"
        if cworld["inputs"] == 44:
            win.append("\nyou used the smallest amount of inputs possible!")
        print(win)
        print("play again? y/n")
        while True:
            replay = input("")
            if replay == "y" or replay == "n":
                break
            else:
                print("invlaid. enter y or n")
        if replay == "y":
            cworld = world.createWorld()
        elif replay == "n":
            print("quitting")
            return "quit"
        return cworld
    elif cworld["status"] == "quitting":
        print("quitting")
        return "quit"


def main():
    world.start()
    cworld = world.createWorld()
    while True:
        render(cworld)
        while True:
            buffer = option.update(cworld, input(""))
            if buffer != "retry":
                cworld = buffer
                break
        action = renderEnd(cworld)
        if action == "":
            pass
        elif action == "quit":
            break
        else:
            cworld = action


main()
