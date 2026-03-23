from brightree import Brightree


def main() -> None:
    client = Brightree("username", "password")

    patient = client.Patient().PatientFetchByBrightreeID(12345)
    doctors = client.Doctor().DoctorSearch({"LastName": "Smith"})

    print("Patient response:", patient)
    print("Doctor search response:", doctors)


if __name__ == "__main__":
    main()
