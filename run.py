import re

import world
import option


def render(cworld):
    if cworld["player"]["inventory"]:
        print("\n\ninventory:")
        for item in cworld["player"]["inventory"]:
            print(item)
    print(f"\n{cworld["map"][cworld["player"]["location"]]["about"]}")


def main():
    world.start()
    cworld = world.createWorld()
    while True:
        render(cworld)
        print(f"options: {re.sub("'", " ", str(option.getOptions(cworld)))}")
        while True:
            buffer = option.update(cworld, input(""))
            if buffer != "retry":
                cworld = buffer
                break
        if cworld["status"] == "won":
            print("you won the game")
            break
        elif cworld["status"] == "quitting":
            print("quitting")
            break


main()
