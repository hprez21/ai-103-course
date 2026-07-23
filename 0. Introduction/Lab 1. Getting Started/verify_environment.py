import sys
import token

from azure.identity import DefaultAzureCredential


def main() -> None:
    credential = DefaultAzureCredential()
    token = credential.get_token("https://management.azure.com/.default")

    print(f"Python: {sys.version.split()[0]}")
    print("Azure authentication: successful")
    print(f"Token expiration timestamp: {token.expires_on}")


if __name__ == "__main__":
    main()