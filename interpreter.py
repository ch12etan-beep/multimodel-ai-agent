from reference_ranges import reference_ranges


def interpret_parameter(name, value):

    minimum = reference_ranges[name]["min"]
    maximum = reference_ranges[name]["max"]

    if value < minimum:
        return "LOW"

    elif value > maximum:
        return "HIGH"

    else:
        return "NORMAL"