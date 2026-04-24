#!/usr/bin/env python
"""
Test script to verify 404 page functionality
"""
import requests
import sys

def test_404_page():
    """Test the 404 page by accessing non-existent URLs"""
    
    base_url = "http://127.0.0.1:8000"
    
    # Test cases that should trigger 404
    test_urls = [
        "/product_details/999/",  # Non-existent product
        "/product_details/9999/", # Another non-existent product  
        "/non-existent-page/",     # Random non-existent page
    ]
    
    print("Testing 404 page functionality...")
    print("=" * 50)
    
    for url in test_urls:
        try:
            full_url = base_url + url
            response = requests.get(full_url, timeout=5)
            
            print(f"URL: {full_url}")
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 404:
                print("Result: SUCCESS - 404 page returned")
                # Check if it contains our custom 404 content
                if "Product Not Found" in response.text or "404" in response.text:
                    print("Custom 404 page detected!")
                else:
                    print("Default 404 page (not custom)")
            else:
                print(f"Result: UNEXPECTED - Got {response.status_code} instead of 404")
            
            print("-" * 30)
            
        except requests.exceptions.RequestException as e:
            print(f"Error testing {url}: {e}")
            print("-" * 30)
    
    # Test the direct 404 page URL
    try:
        print("Testing direct 404 page URL...")
        response = requests.get(f"{base_url}/404/", timeout=5)
        print(f"Direct 404 URL Status: {response.status_code}")
        if response.status_code == 200:
            print("Direct 404 page works!")
        print("=" * 50)
    except requests.exceptions.RequestException as e:
        print(f"Error testing direct 404 URL: {e}")

if __name__ == "__main__":
    test_404_page()
