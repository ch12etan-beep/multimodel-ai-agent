from reference_ranges import reference_ranges


# Convert different units to standard units
def standardize_unit(name, value, unit):

    unit = unit.strip().lower()

    # Hemoglobin
    if name == "hemoglobin":

        if unit == "g/dl":
            return value, "g/dL"

        return None, None

    # Glucose
    elif name == "glucose":

        if unit == "mg/dl":
            return value, "mg/dL"

        # mmol/L -> mg/dL
        elif unit in ["mmol/l", "mmol/litre"]:
            return value * 18.018, "mg/dL"

        return None, None

    # Platelets
    elif name == "platelets":

        if unit in ["/µl", "/μl", "/ul", "cells/µl", "cells/μl", "cells/ul"]:
            return value, "/µL"

        return None, None

    # WBC
    elif name == "wbc":

        if unit in ["/µl", "/μl", "/ul", "cells/µl", "cells/μl", "cells/ul"]:
            return value, "/µL"

        return None, None

    return None, None


def validate_parameter(name, data):

    # Check parameter
    if name not in reference_ranges:
        return False, "Unknown parameter", data

    # Check value
    if "value" not in data:
        return False, "Value missing", data

    # Check unit
    if "unit" not in data:
        return False, "Unit missing", data

    value = data["value"]
    unit = data["unit"]

    # Check numeric
    if not isinstance(value, (int, float)):
        return False, "Value must be numeric", data

    # Standardize unit
    new_value, new_unit = standardize_unit(
        name,
        value,
        unit
    )

    if new_value is None:
        return False, f"Unsupported unit: {unit}", data

    # Create standardized data
    standardized_data = {
        "value": new_value,
        "unit": new_unit
    }

    return True, "Valid", standardized_data