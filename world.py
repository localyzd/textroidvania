def start():
    print("\n\nTEXTROIDVANIA")
    print("you are in a dungeon or something and you must escape\n")


def createWorld():
    world = {
        "status": "playing",
        "inputs": 0,
        "player": {
            "inventory": [],
            "location": "start",
            "door-tries": {
                "rb3": 0,
                "ub3": 0,
                "kicked-in": 0
            },
            "gap-tries": {
                "udc": 0,
                "ldc": 0
            },
            "mirror-tries": 0
        },
        "map": {
            "start": {
                "about": "the room you started in",
                "next": {
                    "up": "up-dash-check",
                    "down": "mirrorwalk-check-1",
                    "left": "wings-check",
                    "right": "right-blank-1"
                }
            },
            "right-blank-1": {
                "about": "an empty room with two doors leading left and right",
                "next": {
                    "left": "start",
                    "right": "right-blank-2"
                }
            },
            "right-blank-2": {
                "about": "an empty room with three doors leading up, down, and left",
                "next": {
                    "up": "right-key-room",
                    "down": "right-blank-3",
                    "left": "right-blank-1"
                }
            },
            "right-key-room": {
                "about": "a room with a key and a door leading down",
                "item": "key 1",
                "next": {
                    "down": "right-blank-2"
                }
            },
            "right-blank-3": {
                "about": "an empty room with two doors leading up and right",
                "next": {
                    "up": "right-blank-2",
                    "right": "dash"
                }
            },
            "dash": {
                "about": "a room with an orb engraved with a gust of wind and a door leading left",
                "item": "dash",
                "next": {
                    "left": "right-blank-3"
                }
            },
            "up-dash-check": {
                "about": "a room with a gap too wide to jump and two doors leading up and down",
                "next": {
                    "up": "up-blank-1",
                    "down": "start"
                }
            },
            "up-blank-1": {
                "about": "an empty room with two doors leading up and down",
                "next": {
                    "up": "up-blank-2",
                    "down": "up-dash-check"
                }
            },
            "up-blank-2": {
                "about": "an empty room with three doors leading left, right, and down",
                "next": {
                    "down": "up-blank-1",
                    "left": "wings",
                    "right": "up-blank-3"
                }
            },
            "up-blank-3": {
                "about": "an empty room with two doors leading left and right",
                "next": {
                    "left": "up-blank-2",
                    "right": "mirrorwalk"
                }
            },
            "wings": {
                "about": "a room with an orb engraved with a pair of wings and a door leading right",
                "item": "wings",
                "next": {
                    "right": "up-blank-2"
                }
            },
            "mirrorwalk": {
                "about": "a room with an orb engraved with a mirror and a door leading left",
                "item": "mirrorwalk",
                "next": {
                    "left": "up-blank-3"
                }
            },
            "wings-check": {
                "about": "a room with a tall wall in the middle and two doors leading left and right",
                "next": {
                    "left": "left-dash-check",
                    "right": "start"
                }
            },
            "left-dash-check": {
                "about": "a room with a gap too wide to jump and two doors leading left and right",
                "next": {
                    "left": "left-key-room",
                    "right": "wings-check"
                }
            },
            "left-key-room": {
                "about": "a room with a key and a door leading right",
                "item": "key 2",
                "next": {
                    "right": "left-dash-check"
                }
            },
            "mirrorwalk-check-1": {
                "about": "a room with a door leading up and a mirror, through which you can see a larger room",
                "next": {
                    "up": "start",
                    "inspect mirror": "mirror-room"
                }
            },
            "mirror-room": {
                "about": "a room with two mirrors",
                "next": {
                    "top": "mirrorwalk-check-1",
                    "bottom": "mirrorwalk-check-2"
                }
            },
            "mirrorwalk-check-2": {
                "about": "a room with a door leading down and a mirror, through which you can see a larger room",
                "next": {
                    "down": "win-room",
                    "inspect mirror": "mirror-room"
                }
            },
            "win-room": {
                "about": "a room with a stairway to the surface",
                "next": {
                    "go up": "surface"
                }
            }
        }
    }
    return world
