#!/usr/bin/env python3
"""
Test if routes are properly registered
"""

import sys
from pathlib import Path

# Add backend to path
sys.path.append(str(Path("backend")))

def test_routes():
    """Test route registration"""
    try:
        from app import app
        
        print("Testing route registration...")
        
        # Get all registered routes
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append(f"{rule.methods} {rule.rule}")
        
        print(f"Total routes registered: {len(routes)}")
        
        # Check for auth routes
        auth_routes = [route for route in routes if '/api/auth' in route]
        print(f"Auth routes found: {len(auth_routes)}")
        
        for route in auth_routes:
            print(f"  - {route}")
        
        # Check for other important routes
        important_routes = [
            '/api/health',
            '/api/auth/login',
            '/api/auth/signup',
            '/api/profile',
            '/api/predict'
        ]
        
        print("\nChecking important routes:")
        for route in important_routes:
            found = any(route in r for r in routes)
            status = "FOUND" if found else "MISSING"
            print(f"  {route}: {status}")
        
        return len(auth_routes) > 0
        
    except Exception as e:
        print(f"FAIL: Route test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_routes()


