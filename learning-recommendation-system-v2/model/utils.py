def level_rank(level):
    return {
        "Beginner": 1,
        "Intermediate": 2,
        "Advanced": 3
    }.get(level, 1)
