# Flask API Base Project

A clean and simple base project for building RESTful APIs with Flask.

## Features

- ✅ Flask 3.0 with application factory pattern
- ✅ CORS support for cross-origin requests
- ✅ Environment-based configuration (Development, Production, Testing)
- ✅ Health check endpoint
- ✅ Sample API endpoints
- ✅ Environment variables support with python-dotenv

## Project Structure

```
.
├── app.py              # Main application file with Flask app factory
├── config.py           # Configuration classes for different environments
├── requirements.txt    # Python dependencies
├── .env.example       # Example environment variables file
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file with your configuration
   ```

## Running the Application

### Development Mode

```bash
python app.py
```

Or using Flask CLI:
```bash
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Root Endpoint
- **URL:** `/`
- **Method:** GET
- **Response:**
  ```json
  {
    "message": "Welcome to Flask API",
    "status": "running",
    "version": "1.0.0"
  }
  ```

### Health Check
- **URL:** `/health`
- **Method:** GET
- **Response:**
  ```json
  {
    "status": "healthy",
    "service": "Flask API"
  }
  ```

### Sample API Endpoint
- **URL:** `/api/v1/hello`
- **Method:** GET
- **Response:**
  ```json
  {
    "message": "Hello from Flask API!",
    "endpoint": "/api/v1/hello"
  }
  ```

## Configuration

The application supports multiple configuration environments:

- **Development:** Debug mode enabled, detailed error messages
- **Production:** Debug mode disabled, optimized for production
- **Testing:** Configuration for running tests

Set the environment using the `FLASK_ENV` variable in your `.env` file.

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
PORT=5000
```

## Testing the API

You can test the API using curl:

```bash
# Test root endpoint
curl http://localhost:5000/

# Test health check
curl http://localhost:5000/health

# Test sample API endpoint
curl http://localhost:5000/api/v1/hello
```

Or use tools like Postman, Insomnia, or HTTPie.

## Next Steps

This is a base project. You can extend it by:

1. Adding more API routes and blueprints
2. Integrating a database (SQLAlchemy, MongoDB, etc.)
3. Adding authentication and authorization (JWT, OAuth)
4. Implementing request validation
5. Adding logging and monitoring
6. Writing unit and integration tests
7. Setting up CI/CD pipelines

## License

This project is open source and available under the MIT License.