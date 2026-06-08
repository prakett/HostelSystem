#!/usr/bin/env python
"""
Script to create demo users for login testing
"""
import sys
from app.extensions import db, bcrypt
from app.models.user import User
from app import create_app

def create_demo_users():
    app = create_app()

    with app.app_context():
        # Demo users to create
        demo_users = [
            {
                "email": "student@example.com",
                "username": "demostudent",
                "password": "password123",
                "hostel": "Smol",
                "room_no": "101",
                "role": "student"
            },
            {
                "email": "admin@example.com",
                "username": "demoadmin",
                "password": "admin123",
                "hostel": "Medium",
                "room_no": "201",
                "role": "admin"
            }
        ]

        for user_data in demo_users:
            # Check if user already exists
            existing_user = User.query.filter_by(email=user_data["email"]).first()
            if existing_user:
                print(f"✓ User {user_data['email']} already exists")
                continue

            # Hash password and create user
            hashed_password = bcrypt.generate_password_hash(
                user_data["password"]
            ).decode("utf-8")

            user = User(
                email=user_data["email"],
                username=user_data["username"],
                password=hashed_password,
                hostel=user_data["hostel"],
                room_no=user_data["room_no"],
                role=user_data["role"]
            )

            db.session.add(user)
            print(f"✓ Created user: {user_data['email']} (Role: {user_data['role']})")

        try:
            db.session.commit()
            print("\n✓ Demo users created successfully!")
            print("\nLogin Credentials:")
            print("=" * 50)
            for user in demo_users:
                print(f"Email: {user['email']}")
                print(f"Password: {user['password']}")
                print(f"Role: {user['role']}")
                print("-" * 50)
        except Exception as e:
            db.session.rollback()
            print(f"✗ Error creating users: {e}")
            return False

    return True

if __name__ == "__main__":
    success = create_demo_users()
    sys.exit(0 if success else 1)

