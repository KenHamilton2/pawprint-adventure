
locations = {
    "home": {
        "description": "You are at home. You see tiny paw prints leading toward the yard.",
        "connections": ["yard"]
    },

    "yard": {
        "description": "You are in the yard. Paw prints lead back home and toward the park.",
        "connections": ["home", "park"]
    },

    "park": {
        "description": "You are at the park. You see paw prints near a tree.",
        "connections": ["yard"]
    }
}