# Subscription System FastAPI

A robust FastAPI-based backend application demonstrating a complete subscription and content delivery platform. This system includes user authentication, subscription plan management, mock payment processing, and role-based content access.

## Features

- **User Authentication**: Secure registration and login using JWT (JSON Web Tokens) and bcrypt password hashing.
- **Subscription Management**: Supports multiple subscription tiers (e.g., Basic, Standard, Premium). Users can subscribe to plans and manage their active subscriptions.
- **Mock Payment Checkout**: Simulated payment integration to process subscription purchases securely.
- **Premium Content Access**: Content playback and access are properly gated behind active subscription checks.
- **User Profiles**: Supports creating multiple watching profiles per user account.
- **Interactions**: Users can like or dislike content, and the API tracks interaction statistics.

## Project Structure

- `app/main.py`: The entry point for the FastAPI application.
- `app/routes/`: Contains all the API endpoint definitions (`auth`, `content`, `interaction`, `profile`, `subscription`).
- `app/models/`: SQLAlchemy ORM models representing the database schema.
- `app/schemas/`: Pydantic models for request validation and response serialization.
- `app/database.py`: Database connection setup.
- `app/config.py`: Application configuration loading from `.env`.
- `app/utils/`: Common utilities including authentication dependencies and password hashing.
- `seed.py`: A script to seed the database with default subscription plans, genres, content, and an admin user.
- `verify.py`: A testing script to verify all core API flows.

## Setup and Installation

1. **Create a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Environment Variables**:
   Ensure you have a `.env` file in the root directory.
   ```bash
   # Example .env contents
   SQLALCHEMY_DATABASE_URI=sqlite:///./subscription.db
   SECRET_KEY=your_super_secret_key
   ALGORITHM=HS256
   PROJECT_NAME="Subscription System Fastapi"
   ```

4. **Seed the Database**:
   Run the seeding script to populate initial plans, genres, content, and an admin account.
   ```bash
   python seed.py
   ```
   *Admin Credentials*:
   - Email: `admin@example.com`
   - Password: `admin123`

5. **Run the Server**:
   Start the FastAPI development server:
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000).
   Interactive API documentation (Swagger UI) is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Testing

You can use the provided `verify.py` script to run automated tests against the major features (requires the server to be running in another terminal):
```bash
python verify.py
```
