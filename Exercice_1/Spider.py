#!/usr/bin/env python3
import sys
import requests
import re

OPTIONS = ['r','p','l']

# This function is supposed to check for the url input weather it exists ot not and if it is reachable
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


def Regex_check(op) -> bool :
    i = 0
    reg = ""
    while(i <= 0):
        reg = re.search("^(?:-r(?:\s+-l\s+\d+)?(?:\s+-p\s+\S+)?|-p\s+\S+)?$", )


def Checker(op, url):
    Check_Url(url)
    Regex_check(op)


def main():
    try: 
        assert len(sys.argv) >= 3, "USAGE: [EXEC] [FLAGS] [URL]"
        op = []
        for val in sys.argv[:-1]:
            op = val
        Checker(op, sys.argv[-1])
    except AssertionError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()