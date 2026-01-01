"""
Authentication module for the Todo CLI application.
Handles user login, registration, and session management.
"""
import random
from typing import Dict, Optional


class AuthManager:
    def __init__(self):
        self.users = {}  # In-memory user storage
        self.current_user = None
        self.max_attempts = 3
        self.greetings = [
            "Hello {name}!",
            "Welcome back, {name}!",
            "Good day, {name}!",
            "Greetings, {name}!",
            "Nice to see you, {name}!",
            "Hey there, {name}!",
            "Welcome, {name}!"
        ]

    def authenticate(self) -> bool:
        """Handle user authentication with in-memory credentials"""
        print("\n=== Todo CLI App Authentication ===")

        attempts = 0
        while attempts < self.max_attempts:
            name = input("Enter your name: ").strip()
            password = input("Enter your password: ").strip()

            if name in self.users:
                # Existing user
                if self.users[name] == password:
                    self.current_user = name
                    greeting = random.choice(self.greetings).format(name=name)
                    print(f"\n{greeting}")
                    return True
                else:
                    print("Invalid credentials. Please try again.")
            else:
                # New user - register them
                self.users[name] = password
                self.current_user = name
                greeting = random.choice(self.greetings).format(name=name)
                print(f"\n{greeting}")
                return True

            attempts += 1
            remaining = self.max_attempts - attempts
            if remaining > 0:
                print(f"Remaining attempts: {remaining}")

        print("Maximum login attempts reached. Exiting.")
        return False

    def get_current_user(self) -> Optional[str]:
        """Get the currently authenticated user"""
        return self.current_user