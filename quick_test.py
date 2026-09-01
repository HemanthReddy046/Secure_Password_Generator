#!/usr/bin/env python3
"""
Quick test to verify both desktop and web versions work
"""

import sys
import os

def test_desktop_app():
    """Test the desktop application components."""
    print("🖥️ Testing Desktop Application...")
    
    try:
        # Test password generator
        sys.path.insert(0, 'src')
        from password_generator import PasswordGenerator, PasswordConfig
        
        generator = PasswordGenerator()
        config = PasswordConfig(length=12, uppercase=True, lowercase=True, numbers=True, symbols=True)
        
        password = generator.generate_password(config)
        print(f"   ✅ Generated password: {password}")
        
        analysis = generator.analyze_strength(password)
        print(f"   ✅ Password strength: {analysis['level']} ({analysis['score']}/100)")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Desktop app test failed: {e}")
        return False

def test_web_components():
    """Test web application components."""
    print("\n🌐 Testing Web Application Components...")
    
    try:
        # Add current directory to path to import the main app.py
        sys.path.insert(0, '.')
        import app as web_app
        print("   ✅ Flask app imports successfully")
        
        # Test template exists
        if os.path.exists('templates/index.html'):
            print("   ✅ Web template exists")
        else:
            print("   ❌ Web template missing")
            return False
            
        # Test with test client
        with web_app.app.test_client() as client:
            # Test health endpoint
            response = client.get('/health')
            if response.status_code == 200:
                print("   ✅ Health endpoint working")
            else:
                print(f"   ❌ Health endpoint failed: {response.status_code}")
                return False
            
            # Test main page
            response = client.get('/')
            if response.status_code == 200:
                print("   ✅ Main page loads")
            else:
                print(f"   ❌ Main page failed: {response.status_code}")
                return False
            
            # Test password generation API
            response = client.post('/api/generate', 
                                 json={'length': 16, 'uppercase': True, 'lowercase': True, 'numbers': True, 'symbols': True})
            if response.status_code == 200:
                data = response.get_json()
                if data['success'] and len(data['password']) == 16:
                    print(f"   ✅ Password API working: {data['password']}")
                else:
                    print("   ❌ Password API response invalid")
                    return False
            else:
                print(f"   ❌ Password API failed: {response.status_code}")
                return False
        
        return True
        
    except Exception as e:
        print(f"   ❌ Web app test failed: {e}")
        return False

def test_deployment_files():
    """Test deployment configuration files."""
    print("\n📦 Testing Deployment Configuration...")
    
    required_files = [
        'Procfile',
        'requirements.txt', 
        'runtime.txt',
        'render.yaml',
        'vercel.json',
        'Dockerfile',
        'DEPLOYMENT.md'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} missing")
            missing_files.append(file)
    
    if missing_files:
        print(f"   ⚠️  Missing deployment files: {missing_files}")
        return False
    else:
        print("   ✅ All deployment files present")
        return True

def main():
    """Run all tests."""
    print("🔐 Secure Password Generator - Deployment Readiness Test")
    print("=" * 60)
    
    tests = [
        ("Desktop App", test_desktop_app),
        ("Web App", test_web_components), 
        ("Deployment Files", test_deployment_files)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        if test_func():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"📊 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED!")
        print("\n🚀 Your application is ready for deployment!")
        print("\n📋 Next steps:")
        print("   1. Commit your changes: git add . && git commit -m 'Add web deployment'")
        print("   2. Push to GitHub: git push origin main")  
        print("   3. Choose a deployment platform:")
        print("      • Render: render.com (recommended)")
        print("      • Heroku: heroku.com")
        print("      • Vercel: vercel.com") 
        print("      • See DEPLOYMENT.md for more options")
        print("\n🌐 Both desktop and web versions are working perfectly!")
        return True
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)