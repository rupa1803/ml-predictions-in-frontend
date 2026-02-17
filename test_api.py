import requests
import json

BASE_URL = "http://127.0.0.1:5000"


def test_api_info():
    print("🔍 Testing /api/info endpoint")

    response = requests.get(f"{BASE_URL}/api/info")

    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

    print()


def test_single_prediction():
    print("🤖 Testing /api/predict endpoint")

    data = {
        "features": [5.1, 3.5, 1.4, 0.2]
    }

    response = requests.post(
        f"{BASE_URL}/api/predict",
        json=data
    )

    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

    print()


if __name__ == "__main__":
    print("=" * 60)
    print("🌸 ML API Testing Script")
    print("=" * 60)
    print()

    test_api_info()
    test_single_prediction()
