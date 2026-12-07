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
        if cworld["status"] == "won":
            print("you won the game")
            print("play again? y/n")
            while True:
                replay = input("")
                if replay == "y" or replay == "n":
                    break
                else:
                    print("invalid. enter y or n.")
            if replay == "y":
                pass
            elif replay == "n":
                break
        elif cworld["status"] == "quitting":
            print("quitting")
            break


main()
