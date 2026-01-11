#!/usr/bin/env python3
import sys
import requests

OPTIONS = ['r','p','l']

def Check_Url(url) -> bool :
    try:
        request = requests.head(url, timeout=5)
        if request.status_code < 400:
            return True
        else:
            print(f"Error: URL exists but returned with status code: {request.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"Connection error: Could not connect to the URL {url}")
        return False
    except requests.exceptions.Timeout:
        print(f"Timeout error: The request timed out for the URL {url}")
        return False
    except requests.exceptions.RequestException as e:
        print(f"An unexpected error occurred: {e}")
        return False
    

def Checker(op, url):
    Check_Url(url)
    

def main():
    try: 
        assert len(sys.argv) >= 3, "USAGE: [EXEC] [FLAGS] [URL]"
        Checker("wait", sys.argv[-1])
    except AssertionError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()