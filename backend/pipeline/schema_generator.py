def generate_schema(architecture):

    return {

        "ui": {

            "pages": architecture["pages"]

        },


        "api": {

            "endpoints": architecture["apis"]

        },


        "database": {

            "tables": architecture["database"]

        },


        "auth": {

            "roles": [
                "admin",
                "user"
            ]

        }

    }