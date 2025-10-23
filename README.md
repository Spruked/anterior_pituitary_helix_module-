# Anterior Pituitary Helix Module

A modular, containerized Python system for simulating and analyzing core principles of the anterior pituitary helix, including rational constraints and ethical traceability.

## Features
- Modular architecture for core principles and helix logic
- API for easy integration and extension
- Unit tests for rational and ethical constraints
- Docker and docker-compose support for containerized deployment

## Project Structure
```
anterior_helix_module/
├── .dockerignore
├── .git/
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── LICENSE
├── README.md
├── main.py
├── requirements.txt
├── tree.txt
├── anterior_helix_module/
│   ├── __init__.py
│   ├── anterior_pituitary_helix.py
│   ├── config.json
│   ├── core_principles.py
│   ├── ethics_trace_test.py
│   ├── harmonizer_cb.py
│   ├── routes.py
│   ├── trace_logger.py
│   └── vault_loader.py
├── modules/
│   └── __init__.py
└── tests/
    ├── __init__.py
    ├── test_exports.py
    └── test_logic.py
```

## Getting Started

### Prerequisites
- Python 3.10+
- Docker (optional, for containerized usage)

### Running Locally
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the module:
   ```bash
   python main.py
   ```

### Running with Docker
1. Build and run the container:
   ```bash
   docker-compose up --build
   ```

### Running the API Server
1. Start the FastAPI server:
   ```bash
   pip install uvicorn
   uvicorn anterior_helix_module.routes:app --reload
   ```
2. Open http://localhost:8000/docs for the API documentation.

## Testing
Run unit tests with:
```bash
python -m unittest discover tests
```

Or with pytest:
```bash
pip install pytest
pytest tests/
```

## Troubleshooting

### Unwanted Folder Issue
If the `containerized_anterior_pituitary_helix` folder keeps reappearing (VS Code glitch), run:
```bash
# One-time cleanup
.\cleanup.ps1

# Monitor and auto-remove (run in background)
.\cleanup.ps1 -Monitor
```

Or manually:
```bash
rm -rf modules/containerized_anterior_pituitary_helix
```

## License
MIT License. See [LICENSE](LICENSE) for details.
