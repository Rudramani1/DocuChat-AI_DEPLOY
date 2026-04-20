import os
import requests

def test_gemini():
    print("Reading .env file...")
    # Load key from .env manually to avoid needing python-dotenv for testing
    env_path = '.env'
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                if 'GEMINI_API_KEY' in line:
                    # Handle spacing around the equals sign
                    key = line.split('=', 1)[1].strip()
                    os.environ['GEMINI_API_KEY'] = key
    
    api_key = os.environ.get('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ Error: GEMINI_API_KEY not found in .env")
        return

    print(f"Found API Key ending in: ...{api_key[-4:]}")
    print("Sending request to Gemini API...")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={api_key}"
    payload = {
        "contents": [{
            "parts": [{"text": "Say 'The Gemini API is working perfectly!' and nothing else."}]
        }]
    }
    
    try:
        response = requests.post(url, json=payload, headers={'Content-Type': 'application/json'}, timeout=10)
        
        # If the API key is invalid, it usually returns a 400 Bad Request
        if not response.ok:
            print("\n❌ FAILED! API Error:")
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text}")
            return
            
        data = response.json()
        message = data["candidates"][0]["content"]["parts"][0]["text"]
        print("\n✅ SUCCESS! Connection established. Response from Gemini:")
        print(f"   \"{message.strip()}\"")
        
    except requests.exceptions.RequestException as e:
        print("\n❌ FAILED! Network or connection error:")
        print(str(e))
    except (KeyError, IndexError) as e:
        print("\n❌ FAILED! Unexpected response format:")
        print(response.text)

if __name__ == "__main__":
    test_gemini()
