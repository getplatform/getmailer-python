# GetMailer Python SDK - Installation Guide

## For Users

### Install from PyPI (when published)

```bash
pip install getmailer
```

### Verify Installation

```python
python -c "from getmailer import GetMailer; print('GetMailer SDK installed successfully!')"
```

## For Developers

### 1. Clone Repository

```bash
git clone https://github.com/getplatform/getmailer.git
cd getmailer/packages/sdk-python
```

### 2. Create Virtual Environment (Recommended)

```bash
# Using venv
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Or using conda
conda create -n getmailer python=3.11
conda activate getmailer
```

### 3. Install in Development Mode

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Or without dev dependencies
pip install -e .
```

### 4. Verify Installation

```bash
# Run tests
pytest

# Check types
mypy getmailer

# Run examples
python examples.py
```

## Requirements

- Python >= 3.8
- pip >= 21.0 (recommended)

## Dependencies

### Runtime Dependencies
- httpx >= 0.24.0
- typing-extensions >= 4.0.0 (Python < 3.11)

### Development Dependencies
- pytest >= 7.0.0
- pytest-asyncio >= 0.21.0
- pytest-httpx >= 0.22.0
- pytest-cov >= 4.0.0
- black >= 23.0.0
- mypy >= 1.0.0
- ruff >= 0.1.0

## Troubleshooting

### Issue: "No module named 'getmailer'"

**Solution**: Make sure you've installed the package:
```bash
pip install -e .
```

### Issue: "ModuleNotFoundError: No module named 'httpx'"

**Solution**: Install dependencies:
```bash
pip install httpx typing-extensions
```

### Issue: Type errors in IDE

**Solution**: Install with dev dependencies for full type support:
```bash
pip install -e ".[dev]"
```

### Issue: Import errors with AsyncGetMailer

**Solution**: Ensure you're using Python 3.8+:
```bash
python --version  # Should be 3.8 or higher
```

## Building from Source

### Build Distribution Files

```bash
# Install build tools
pip install build twine

# Build package
python -m build

# This creates:
# - dist/getmailer-0.1.0.tar.gz (source)
# - dist/getmailer-0.1.0-py3-none-any.whl (wheel)
```

### Install from Local Build

```bash
pip install dist/getmailer-0.1.0-py3-none-any.whl
```

### Upload to PyPI (Maintainers Only)

```bash
# Test PyPI
python -m twine upload --repository testpypi dist/*

# Production PyPI
python -m twine upload dist/*
```

## Platform-Specific Notes

### macOS

```bash
# Use Homebrew Python (recommended)
brew install python3
python3 -m pip install getmailer
```

### Linux

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install python3 python3-pip
pip3 install getmailer

# Fedora/RHEL
sudo dnf install python3 python3-pip
pip3 install getmailer
```

### Windows

```bash
# Install Python from python.org
# Then in Command Prompt or PowerShell:
py -m pip install getmailer
```

## Docker Usage

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install getmailer
RUN pip install getmailer

# Copy your application
COPY . .

CMD ["python", "your_app.py"]
```

## IDE Setup

### VS Code

Add to `.vscode/settings.json`:
```json
{
  "python.linting.enabled": true,
  "python.linting.mypyEnabled": true,
  "python.formatting.provider": "black",
  "python.analysis.typeCheckingMode": "basic"
}
```

### PyCharm

1. Go to Settings → Project → Python Interpreter
2. Click "+" to add package
3. Search for "getmailer" and install
4. Enable type checking in Settings → Editor → Inspections → Python

## Next Steps

After installation:

1. Get your API key from https://getmailer.com/dashboard/settings/api-keys
2. Read the [README.md](README.md) for usage examples
3. Check out [examples.py](examples.py) for complete code samples
4. Read the [PACKAGE.md](PACKAGE.md) for detailed API documentation
