import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY=os.getenv('GROQ_API_KEY')
ZAI_API_KEY=os.getenv('ZAI_API_KEY')

def check_environment_variables():
    try:
        if GROQ_API_KEY and ZAI_API_KEY:
            print('API keys have been set!')
        else: print('No API key detected!')
    except Exception as e:
        print(f'Error initializing API key: {e}')

def main():
    check_environment_variables()
    print("Hello from finance-agent!")


if __name__ == "__main__":
    main()
