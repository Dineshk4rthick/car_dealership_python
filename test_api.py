"""
Test script to verify the Flask API endpoints are working correctly
Run this to check if the reports API is returning data properly
"""

import requests
import json

BASE_URL = "http://localhost:5000"

print("=" * 70)
print(" " * 15 + "TESTING FLASK API ENDPOINTS")
print("=" * 70)

def test_endpoint(name, endpoint):
    """Test an API endpoint and display results"""
    try:
        response = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
        print(f"\n[{response.status_code}] {name}")
        print(f"    Endpoint: {endpoint}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"    Response: {json.dumps(data, indent=8)[:500]}")
            return True
        else:
            print(f"    Error: {response.text}")
            return False
    except requests.ConnectionError:
        print(f"\n[ERROR] {name}")
        print(f"    Endpoint: {endpoint}")
        print(f"    Cannot connect to Flask server at {BASE_URL}")
        print(f"    Make sure the Flask app is running (python web_app.py)")
        return False
    except Exception as e:
        print(f"\n[ERROR] {name}")
        print(f"    Endpoint: {endpoint}")
        print(f"    Error: {e}")
        return False

# Test all the report endpoints
print("\nTesting report endpoints...")
print("-" * 70)

endpoints = [
    ("Sales Report", "/api/reports/sales"),
    ("Dashboard Stats", "/api/reports/dashboard"),
    ("Analytics Report", "/api/reports/analytics"),
    ("Cars List", "/api/cars"),
    ("Customers List", "/api/customers"),
]

results = []
for name, endpoint in endpoints:
    result = test_endpoint(name, endpoint)
    results.append((name, result))
    if not result:
        break  # Stop if connection fails

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

if all(r[1] for r in results):
    print("\n✓ All API endpoints are working correctly!")
    print("\nIf the reports page still shows zeros, check:")
    print("  1. Browser console for JavaScript errors (F12)")
    print("  2. Network tab to see if API calls are being made")
    print("  3. Make sure you're viewing http://localhost:5000 in browser")
else:
    failed = [r[0] for r in results if not r[1]]
    print(f"\n✗ Some endpoints failed: {', '.join(failed)}")
    print("\nMake sure the Flask web server is running:")
    print("  python web_app.py")

print("=" * 70)
