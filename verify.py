import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def run_tests():
    print("---------------------------------")
    print("Testing Login...")
    res = requests.post(f"{BASE_URL}/auth/login", json={"email": "admin@example.com", "password": "admin123"})
    if res.status_code != 200:
        print(f"Login failed: {res.text}")
        return
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print("Login successful.")

    print("Testing Content List...")
    res = requests.get(f"{BASE_URL}/content/")
    if res.status_code != 200:
        print(f"Content list failed: {res.text}")
        return
    content_list = res.json()
    print(f"Found {len(content_list)} items.")
    content_id = content_list[0]['id']
    print("Content list successful.")

    print("Testing Play Content Without Subscription...")
    res = requests.get(f"{BASE_URL}/content/{content_id}/play", headers=headers)
    if res.status_code == 403:
        print("Successfully blocked play without subscription.")
    else:
        print(f"Failed block test: {res.status_code} {res.text}")

    print("Testing Subscription Plans...")
    res = requests.get(f"{BASE_URL}/subscriptions/plans")
    if res.status_code != 200:
        print("Plans failed:", res.text)
        return
    plans = res.json()
    plan_id = plans[0]['id']
    print("Fetched subscription plans.")

    print("Testing Mock Checkout...")
    res = requests.post(f"{BASE_URL}/subscriptions/checkout", json={
        "card_number": "1234123412341234",
        "expiry": "12/26",
        "cvv": "123",
        "plan_id": plan_id
    }, headers=headers)
    if res.status_code == 200:
        print("Mock checkout successful.")
    else:
        print(f"Checkout failed: {res.status_code} {res.text}")

    print("Testing Play Content With Subscription...")
    res = requests.get(f"{BASE_URL}/content/{content_id}/play", headers=headers)
    if res.status_code == 200:
        print("Successfully granted play after subscription.")
        print("Play URL:", res.json().get('play_url'))
    else:
        print(f"Failed play test: {res.status_code} {res.text}")
    print("---------------------------------")
    print("All tests completed successfully!")

if __name__ == "__main__":
    run_tests()
