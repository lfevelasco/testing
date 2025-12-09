from flask import Flask, jsonify
from flask_cors import CORS
from config import config
import os


def create_app(config_name=None):
    """Application factory function."""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config.get(config_name, config['default']))
    
    # Enable CORS
    CORS(app)
    
    # Register routes
    register_routes(app)
    
    return app


def register_routes(app):
    """Register application routes."""
    
    @app.route('/')
    def index():
        """Root endpoint."""
        return jsonify({
            'message': 'Welcome to Flask API',
            'status': 'running',
            'version': '1.0.0'
        })
    
    @app.route('/health')
    def health_check():
        """Health check endpoint."""
        return jsonify({
            'status': 'healthy',
            'service': 'Flask API'
        })

    @app.route('/health-v2')
    def health_check_v2():
        """Health check endpoint."""
        return jsonify({
            'status': 'healthy-v2',
            'service': 'Flask API'
        })
    
    @app.route('/api/v1/hello')
    def hello():
        """Sample API endpoint."""
        return jsonify({
            'message': 'Hello from Flask API!',
            'endpoint': '/api/v1/hello'
        })


if __name__ == '__main__':
    app = create_app()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
