from fastapi import FastAPI


def main():
    app=FastAPI()

    @app.get("/")
    def proj_info():
        return {"message": "Hello from open-ai-sdk!"}
    
    @app.get("/about")
    def about():
        return {"message": "This is a sample project to demonstrate the use of open-ai-sdk."}
    
    @app.get("/contact")
    def contact():
        return {"message": "You can contact us at our site"}

    
    print("Hello from open-ai-sdk!")


if __name__ == "__main__":
    main()
