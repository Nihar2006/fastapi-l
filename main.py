import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.app:app",host="0.0.0.0",port = 8000,reload = True) #reload = True means that the server will automatically reload if it detects any changes in the code. This is useful during development, as it allows you to see the effects of your changes without having to manually restart the server each time.
