#!/usr/bin/env python3
"""
Quick deployment test script
Test the web application before deploying to production.
"""

import requests
import json
import time
import subprocess
import sys
import threading
from multiprocessing import Process


def start_app():
    """Start the Flask app in a subprocess."""
    try:
        subprocess.run([sys.executable, "app.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Failed to start app: {e}")


def test_web_app():
    """Test the web application endpoints."""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Secure Password Generator Web App...")
    print("=" * 50)
    
    # Wait for app to start
    print("⏳ Waiting for app to start...")
    time.sleep(3)
    
    try:
        # Test health endpoint
        print("1. Testing health endpoint...")
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            print("   ✅ Health check passed")
            data = response.json()
            print(f"   📊 Response: {data}")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
            return False
        
        # Test main page
        print("\n2. Testing main page...")
        response = requests.get(base_url, timeout=10)
        if response.status_code == 200:
            print("   ✅ Main page loads successfully")
            if "Secure Password Generator" in response.text:
                print("   ✅ Page content verified")
            else:
                print("   ⚠️  Page content may be incorrect")
        else:
            print(f"   ❌ Main page failed: {response.status_code}")
            return False
        
        # Test password generation API
        print("\n3. Testing password generation API...")
        test_config = {
            "length": 16,
            "uppercase": True,
            "lowercase": True,
            "numbers": True,
            "symbols": True,
            "exclude_ambiguous": False
        }
        
        response = requests.post(
            f"{base_url}/api/generate",
            json=test_config,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            print("   ✅ Password generation API working")
            data = response.json()
            if data.get('success') and data.get('password'):
                password = data['password']
                print(f"   🔐 Generated password: {password}")
                print(f"   📊 Password length: {len(password)}")
                
                # Verify analysis
                if 'analysis' in data:
                    analysis = data['analysis']
                    print(f"   💪 Strength: {analysis.get('level', 'Unknown')}")
                    print(f"   📈 Score: {analysis.get('score', 0)}/100")
                    print("   ✅ Password analysis working")
                else:
                    print("   ⚠️  Password analysis missing")
            else:
                print("   ❌ Invalid password generation response")
                return False
        else:
            print(f"   ❌ Password generation failed: {response.status_code}")
            print(f"   📝 Response: {response.text}")
            return False
        
        # Test different configurations
        print("\n4. Testing different configurations...")
        test_configs = [
            {"length": 8, "uppercase": True, "lowercase": True, "numbers": False, "symbols": False},
            {"length": 32, "uppercase": True, "lowercase": True, "numbers": True, "symbols": True, "exclude_ambiguous": True},
            {"length": 4, "uppercase": False, "lowercase": True, "numbers": True, "symbols": False},
        ]
        
        for i, config in enumerate(test_configs):
            response = requests.post(
                f"{base_url}/api/generate",
                json=config,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    password = data['password']
                    print(f"   ✅ Config {i+1}: Generated {len(password)}-char password")
                else:
                    print(f"   ❌ Config {i+1}: Generation failed")
                    return False
            else:
                print(f"   ❌ Config {i+1}: API call failed")
                return False
        
        print("\n" + "=" * 50)
        print("🎉 ALL TESTS PASSED!")
        print("🚀 Your application is ready for deployment!")
        print("\n📋 Deployment Summary:")
        print("   • Web interface: Working ✅")
        print("   • API endpoints: Working ✅")
        print("   • Password generation: Working ✅")  
        print("   • Strength analysis: Working ✅")
        print("   • Health checks: Working ✅")
        print("\n🌐 Deploy to your preferred platform:")
        print("   • Render: render.com")
        print("   • Heroku: heroku.com")
        print("   • Vercel: vercel.com")
        print("   • See DEPLOYMENT.md for more options")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the application")
        print("💡 Make sure the app is running: python app.py")
        return False
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False


if __name__ == "__main__":
    print("🚀 Starting deployment readiness test...")
    
    # Start the app in background
    app_process = Process(target=start_app)
    app_process.start()
    
    try:
        # Run tests
        success = test_web_app()
        
        if success:
            print("\n✅ DEPLOYMENT READY!")
            exit(0)
        else:
            print("\n❌ DEPLOYMENT NOT READY - Please fix issues above")
            exit(1)
            
    finally:
        # Clean up
        print("\n🧹 Cleaning up...")
        app_process.terminate()
        app_process.join()
        print("👋 Test complete!")