#!/usr/bin/env python3
"""
Test script to verify Twilio WhatsApp integration
Run this after setting up your .env file
"""

import os
from dotenv import load_dotenv
from twilio.rest import Client

def test_twilio_setup():
    # Load environment variables
    load_dotenv()
    
    # Get credentials
    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    whatsapp_number = os.getenv('TWILIO_WHATSAPP_NUMBER')
    
    # Validate credentials
    if not account_sid:
        print("❌ TWILIO_ACCOUNT_SID not found in .env")
        return False
        
    if not auth_token:
        print("❌ TWILIO_AUTH_TOKEN not found in .env")
        return False
        
    if not whatsapp_number:
        print("❌ TWILIO_WHATSAPP_NUMBER not found in .env")
        return False
    
    print("✅ Environment variables loaded successfully")
    print(f"📱 Account SID: {account_sid[:8]}...")
    print(f"🔑 Auth Token: {'*' * len(auth_token)}")
    print(f"📞 WhatsApp Number: {whatsapp_number}")
    
    try:
        # Test Twilio client
        client = Client(account_sid, auth_token)
        
        # Test account access
        account = client.api.accounts(account_sid).fetch()
        print(f"✅ Twilio account verified: {account.friendly_name}")
        
        # Get your phone number for testing
        test_phone = input("\n📱 Enter your phone number (with country code, e.g., +923001234567): ")
        
        if test_phone:
            print(f"\n🚀 Sending test message to {test_phone}...")
            
            # Send test message
            message = client.messages.create(
                body="🎉 Twilio WhatsApp integration test successful! Your NeuroNest AI API is ready to send reminders.",
                from_=whatsapp_number,
                to=f"whatsapp:{test_phone}"
            )
            
            print(f"✅ Test message sent successfully!")
            print(f"📧 Message SID: {message.sid}")
            print(f"📊 Status: {message.status}")
            
        return True
        
    except Exception as e:
        print(f"❌ Error testing Twilio: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Testing Twilio WhatsApp Integration...")
    print("=" * 50)
    
    success = test_twilio_setup()
    
    if success:
        print("\n🎉 All tests passed! Your Twilio setup is working correctly.")
        print("💡 You can now use WhatsApp reminders in your NeuroNest AI API.")
    else:
        print("\n💥 Setup incomplete. Please check your credentials and try again.")
        print("📚 Refer to the setup guide for troubleshooting.") 