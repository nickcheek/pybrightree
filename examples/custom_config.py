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
            "SearchParams": {
                "Branch": {"Value": 102},
                "LastName": {"Value": "Smith"},
            },
            "SortParams": [],
            "page": 1,
            "pageSize": 25,
        }
    )

    print("Search response:", result)


if __name__ == "__main__":
    main()
