#!/usr/bin/env python3
"""
Test script to verify deployed NeuroNest AI API on Vercel
Replace YOUR_VERCEL_URL with your actual deployment URL
"""

import requests
import json

# Replace with your actual Vercel deployment URL
VERCEL_URL = "https://hackfest-3-0-backend.vercel.app"

def test_api_endpoint(endpoint, method="GET", data=None):
    """Test an API endpoint"""
    url = f"{VERCEL_URL}{endpoint}"
    
    try:
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=data)
        
        print(f"\n🔗 Testing: {method} {endpoint}")
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ SUCCESS")
            print(f"📝 Response: {response.json()}")
        else:
            print("❌ FAILED")
            print(f"📝 Error: {response.text}")
            
        return response.status_code == 200
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🚀 Testing Deployed NeuroNest AI API on Vercel")
    print("=" * 60)
    print(f"🌐 Base URL: {VERCEL_URL}")
    
    # Test 1: List services (GET endpoint)
    print("\n📋 Test 1: List Services")
    test_api_endpoint("/api/services")
    
    # Test 2: Agent query (POST endpoint) 
    print("\n🤖 Test 2: Agent Query")
    agent_data = {
        "agent_name": "Welcome Agent",
        "message": "Hello, I need help"
    }
    test_api_endpoint("/api/query", "POST", agent_data)
    
    # Test 3: Patient registration
    print("\n👤 Test 3: Patient Registration")
    registration_data = {
        "name": "Test Patient",
        "phone": "923001234567", 
        "age": 30,
        "service": "health"
    }
    test_api_endpoint("/api/register", "POST", registration_data)
    
    # Test 4: Health Check Agent
    print("\n🏥 Test 4: Health Check Agent")
    health_data = {
        "agent_name": "Health Check Agent",
        "message": "I have a headache"
    }
    test_api_endpoint("/api/query", "POST", health_data)
    
    print("\n🎉 Testing completed!")
    print(f"💡 Visit {VERCEL_URL}/docs for full API documentation")

if __name__ == "__main__":
    # Update the VERCEL_URL before running
    if "hackfest-3-0-backend.vercel.app" in VERCEL_URL:
        print("⚠️  Please update VERCEL_URL with your actual deployment URL")
        new_url = input("Enter your Vercel deployment URL: ")
        if new_url:
            VERCEL_URL = new_url.rstrip('/')
    
    main() 