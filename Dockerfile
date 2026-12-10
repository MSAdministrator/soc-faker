FROM python:3.11-slim

# uv for dependency management (https://docs.astral.sh/uv/)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY . /app

# Install into a project virtual environment from the lockfile.
RUN uv sync --frozen --no-dev

# Smoke-test script exercising the generators; edit bin/test.py for dev.
CMD ["uv", "run", "--no-sync", "python", "bin/test.py"]
