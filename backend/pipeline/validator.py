def validate(config):

    errors = []


    # Check UI exists
    if "ui" not in config:

        errors.append(
            "UI configuration missing"
        )


    # Check API exists
    if "api" not in config:

        errors.append(
            "API configuration missing"
        )


    # Check database exists
    if "database" not in config:

        errors.append(
            "Database configuration missing"
        )


    # Check database tables

    if "database" in config:

        if "tables" not in config["database"]:

            errors.append(
                "Database tables missing"
            )


    return errors