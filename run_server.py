import uvicorn


def main():
    """
    Entry point for running the FastAPI application in production-like mode.
    """

    uvicorn.run(
        "app.api:app",
        host="0.0.0.0",
        port=8000,
        reload=False  # production-style setting
    )


if __name__ == "__main__":
    main()