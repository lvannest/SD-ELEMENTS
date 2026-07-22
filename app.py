# Sample DevSecOps Demo Application
import os

def main():
    print("Government of Canada DevSecOps Demo")
    # Placeholder for Protected B compliance checks
    environment = os.getenv("ENV", "Development")
    print(f"Running in {environment} environment.")

if __name__ == "__main__":
    main()
