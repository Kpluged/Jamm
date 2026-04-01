#!/usr/bin/env python3
"""
HOC Capital Club Backend API Testing
Tests all authentication, contact, payment, and membership endpoints
"""

import requests
import sys
import json
from datetime import datetime
from typing import Dict, Any, Optional

class HOCCapitalAPITester:
    def __init__(self, base_url="https://complete-build-18.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
        
        # Test data
        self.admin_email = "admin@hoccapital.com"
        self.admin_password = "admin123"
        self.test_user_email = "testuser@example.com"
        self.test_user_password = "testpass123"
        self.test_user_name = "Test User"
        
        # Test results tracking
        self.tests_run = 0
        self.tests_passed = 0
        self.failed_tests = []
        self.passed_tests = []

    def log_test(self, name: str, success: bool, details: str = ""):
        """Log test result"""
        self.tests_run += 1
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} - {name}")
        if details:
            print(f"    {details}")
        
        if success:
            self.tests_passed += 1
            self.passed_tests.append(name)
        else:
            self.failed_tests.append({"test": name, "details": details})

    def make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, 
                    expected_status: int = 200, cookies: Optional[Dict] = None) -> tuple:
        """Make HTTP request and return success status and response"""
        url = f"{self.api_url}/{endpoint.lstrip('/')}"
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, cookies=cookies)
            elif method.upper() == 'POST':
                response = self.session.post(url, json=data, cookies=cookies)
            elif method.upper() == 'PUT':
                response = self.session.put(url, json=data, cookies=cookies)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, cookies=cookies)
            else:
                return False, {"error": f"Unsupported method: {method}"}

            success = response.status_code == expected_status
            
            try:
                response_data = response.json()
            except:
                response_data = {"status_code": response.status_code, "text": response.text}
            
            return success, response_data
            
        except Exception as e:
            return False, {"error": str(e)}

    def test_health_check(self):
        """Test API health endpoint"""
        success, response = self.make_request('GET', '/')
        
        if success and response.get('message') == 'HOC Capital Club API':
            self.log_test("Health Check", True, "API is healthy")
            return True
        else:
            self.log_test("Health Check", False, f"Response: {response}")
            return False

    def test_admin_login(self):
        """Test admin login"""
        data = {
            "email": self.admin_email,
            "password": self.admin_password
        }
        
        success, response = self.make_request('POST', '/auth/login', data)
        
        if success and response.get('role') == 'admin':
            self.log_test("Admin Login", True, f"Logged in as {response.get('name')}")
            # Store cookies for authenticated requests
            self.admin_cookies = self.session.cookies.get_dict()
            return True
        else:
            self.log_test("Admin Login", False, f"Response: {response}")
            return False

    def test_user_registration(self):
        """Test user registration"""
        data = {
            "email": self.test_user_email,
            "password": self.test_user_password,
            "name": self.test_user_name
        }
        
        success, response = self.make_request('POST', '/auth/register', data)
        
        if success and response.get('email') == self.test_user_email:
            self.log_test("User Registration", True, f"Registered user: {response.get('name')}")
            self.user_cookies = self.session.cookies.get_dict()
            return True
        else:
            self.log_test("User Registration", False, f"Response: {response}")
            return False

    def test_user_login(self):
        """Test user login"""
        data = {
            "email": self.test_user_email,
            "password": self.test_user_password
        }
        
        success, response = self.make_request('POST', '/auth/login', data)
        
        if success and response.get('email') == self.test_user_email:
            self.log_test("User Login", True, f"Logged in as {response.get('name')}")
            self.user_cookies = self.session.cookies.get_dict()
            return True
        else:
            self.log_test("User Login", False, f"Response: {response}")
            return False

    def test_get_current_user(self):
        """Test getting current user info"""
        success, response = self.make_request('GET', '/auth/me', cookies=self.user_cookies)
        
        if success and response.get('email') == self.test_user_email:
            self.log_test("Get Current User", True, f"Retrieved user: {response.get('name')}")
            return True
        else:
            self.log_test("Get Current User", False, f"Response: {response}")
            return False

    def test_contact_form(self):
        """Test contact form submission"""
        data = {
            "name": "Test Contact",
            "email": "test@example.com",
            "phone": "+1234567890",
            "message": "This is a test contact form submission"
        }
        
        success, response = self.make_request('POST', '/contact', data)
        
        if success and response.get('name') == data['name']:
            self.log_test("Contact Form", True, f"Contact submitted with ID: {response.get('id')}")
            return True
        else:
            self.log_test("Contact Form", False, f"Response: {response}")
            return False

    def test_membership_tiers(self):
        """Test getting membership tiers"""
        success, response = self.make_request('GET', '/membership/tiers')
        
        expected_tiers = ['founder', 'elite', 'platinum']
        if success and all(tier in response for tier in expected_tiers):
            self.log_test("Membership Tiers", True, f"Retrieved {len(response)} tiers")
            return True
        else:
            self.log_test("Membership Tiers", False, f"Response: {response}")
            return False

    def test_payment_checkout_unauthorized(self):
        """Test payment checkout without authentication (should fail)"""
        data = {
            "tier": "founder",
            "origin_url": "https://example.com"
        }
        
        success, response = self.make_request('POST', '/payments/checkout', data, expected_status=401)
        
        if success:
            self.log_test("Payment Checkout (Unauthorized)", True, "Correctly rejected unauthorized request")
            return True
        else:
            self.log_test("Payment Checkout (Unauthorized)", False, f"Response: {response}")
            return False

    def test_payment_checkout_authorized(self):
        """Test payment checkout with authentication"""
        data = {
            "tier": "founder",
            "origin_url": "https://example.com"
        }
        
        success, response = self.make_request('POST', '/payments/checkout', data, cookies=self.user_cookies)
        
        if success and 'url' in response and 'session_id' in response:
            self.log_test("Payment Checkout (Authorized)", True, f"Created checkout session: {response.get('session_id')}")
            self.checkout_session_id = response.get('session_id')
            return True
        else:
            self.log_test("Payment Checkout (Authorized)", False, f"Response: {response}")
            return False

    def test_payment_status(self):
        """Test payment status check"""
        if not hasattr(self, 'checkout_session_id'):
            self.log_test("Payment Status", False, "No checkout session ID available")
            return False
            
        success, response = self.make_request('GET', f'/payments/status/{self.checkout_session_id}', 
                                            cookies=self.user_cookies)
        
        if success and 'status' in response:
            self.log_test("Payment Status", True, f"Status: {response.get('status')}")
            return True
        else:
            self.log_test("Payment Status", False, f"Response: {response}")
            return False

    def test_logout(self):
        """Test user logout"""
        success, response = self.make_request('POST', '/auth/logout', cookies=self.user_cookies)
        
        if success and response.get('message') == 'Logged out successfully':
            self.log_test("User Logout", True, "Successfully logged out")
            return True
        else:
            self.log_test("User Logout", False, f"Response: {response}")
            return False

    def test_invalid_login(self):
        """Test login with invalid credentials"""
        data = {
            "email": "invalid@example.com",
            "password": "wrongpassword"
        }
        
        success, response = self.make_request('POST', '/auth/login', data, expected_status=401)
        
        if success:
            self.log_test("Invalid Login", True, "Correctly rejected invalid credentials")
            return True
        else:
            self.log_test("Invalid Login", False, f"Response: {response}")
            return False

    def test_duplicate_registration(self):
        """Test registering with existing email"""
        data = {
            "email": self.test_user_email,  # Already registered
            "password": "newpassword",
            "name": "Duplicate User"
        }
        
        success, response = self.make_request('POST', '/auth/register', data, expected_status=400)
        
        if success:
            self.log_test("Duplicate Registration", True, "Correctly rejected duplicate email")
            return True
        else:
            self.log_test("Duplicate Registration", False, f"Response: {response}")
            return False

    def run_all_tests(self):
        """Run all tests in sequence"""
        print("🚀 Starting HOC Capital Club API Tests")
        print("=" * 50)
        
        # Basic connectivity
        if not self.test_health_check():
            print("❌ Health check failed - stopping tests")
            return False
        
        # Authentication tests
        self.test_admin_login()
        self.test_user_registration()
        self.test_user_login()
        self.test_get_current_user()
        
        # Feature tests
        self.test_contact_form()
        self.test_membership_tiers()
        
        # Payment tests
        self.test_payment_checkout_unauthorized()
        self.test_payment_checkout_authorized()
        self.test_payment_status()
        
        # Logout and error handling
        self.test_logout()
        self.test_invalid_login()
        self.test_duplicate_registration()
        
        # Print summary
        print("\n" + "=" * 50)
        print(f"📊 Test Summary: {self.tests_passed}/{self.tests_run} passed")
        
        if self.failed_tests:
            print("\n❌ Failed Tests:")
            for test in self.failed_tests:
                print(f"  - {test['test']}: {test['details']}")
        
        if self.passed_tests:
            print(f"\n✅ Passed Tests: {len(self.passed_tests)}")
            
        success_rate = (self.tests_passed / self.tests_run * 100) if self.tests_run > 0 else 0
        print(f"📈 Success Rate: {success_rate:.1f}%")
        
        return self.tests_passed == self.tests_run

def main():
    """Main test execution"""
    tester = HOCCapitalAPITester()
    
    try:
        success = tester.run_all_tests()
        return 0 if success else 1
    except Exception as e:
        print(f"❌ Test execution failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())