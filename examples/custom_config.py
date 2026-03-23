from brightree import Brightree


def main() -> None:
    client = Brightree(
        "username",
        "password",
        config={
            "service": {
                "patient": "https://your-brightree-endpoint.example.com/OrderEntryService/patientservice.svc",
            }
        },
    )

    result = client.Patient().PatientSearch(
        {
            "searchRequest": {
                "BranchID": 102,
                "LastName": "Smith",
            },
            "sortRequest": [],
            "pageSize": 25,
            "page": 1,
        }
    )

    print("Search response:", result)


if __name__ == "__main__":
    main()
