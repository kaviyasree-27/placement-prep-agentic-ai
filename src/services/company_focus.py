COMPANY_DATA = {

    "Amazon": [
        "DSA",
        "OS",
        "DBMS"
    ],

    "Zoho": [
        "DSA",
        "SQL",
        "DBMS"
    ],

    "TCS": [
        "Aptitude",
        "SQL",
        "OOP"
    ],

    "Accenture": [
        "Aptitude",
        "DBMS"
    ]
}


def get_company_focus(company):

    return COMPANY_DATA.get(
        company,
        ["DSA"]
    )