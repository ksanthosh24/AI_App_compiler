def execute_app(schema):

    result = {

        "status": "success",

        "application": "generated",

        "pages_created": schema["ui"]["pages"],

        "apis_created": schema["api"]["endpoints"],

        "database_created": schema["database"]["tables"],

        "roles_created": schema["auth"]["roles"]

    }

    return result