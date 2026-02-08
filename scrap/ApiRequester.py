from dotenv import load_dotenv
import os 
import requests

load_dotenv()

class OddsApiRequester:
    
    def __init__(self,
                        url='https://api.odds-api.io/v3',
                        api_key=os.getenv('ODDS_API_KEY')
                        ):
  
        self.url=url
        self.api_key=api_key
   
    def football_request(self):
        response = requests.get(
            self.url,
            params={
                'apiKey': self.api_key,
                'sport': 'football'
            }
        )
        breakpoint()
        events = response.json()
        breakpoint()
        return events

if __name__ == '__main__':
    requester = OddsApiRequester()
    requester.football_request()