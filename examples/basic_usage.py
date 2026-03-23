from brightree import Brightree


def main() -> None:
    client = Brightree("username", "password")

    patient = client.Patient().PatientFetchByBrightreeID(12345)
    doctors = client.Doctor().DoctorSearch(
        {
            "searchRequest": {
                "LastName": "Smith",
            },
            "sortRequest": [],
            "pageSize": 25,
            "page": 1,
        }
    )

    print("Patient response:", patient)
    print("Doctor search response:", doctors)


if __name__ == "__main__":
    main()
