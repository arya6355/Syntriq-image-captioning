def classify_scene(objects):

    objects = [obj.lower() for obj in objects]

    if "potted plant" in objects:
        return "Garden Scene"

    if "dog" in objects:
        return "Nature Scene"

    if "person" in objects and "laptop" in objects:
        return "Workstation"

    if "car" in objects:
        return "Urban Scene"

    return "General Scene"          