# package import statement


from SmartApi import SmartConnect 
from logzero import logger
import pyotp
import os 
from dotenv import load_dotenv

load_dotenv()


class SmartAPIHandler:
    def __init__(self):
        self.api_key = os.environ['API_KEY']
        self.username = os.environ['USERNAME']
        self.password = os.environ['PASSWORD']
        self.smart_api = SmartConnect(self.api_key)
        self.logger = logger
        self.token = os.getenv('TOKEN')
        self.auth_token = None
        self.refresh_token = None
        self.feed_token = None
        self.exchanges = None

    def generate_totp(self):
        try:
            totp = pyotp.TOTP(self.token).now()
            return totp
        except Exception as e:
            self.logger.error("Invalid Token: The provided token is not valid.")
            raise e

    def authenticate(self):
        totp = self.generate_totp()
        try:
            data = self.smart_api.generateSession(self.username, self.password, totp)
            print(totp)
            if data['status'] == False:
                self.logger.error(data)
                return False
            
            self.auth_token = data['data']['jwtToken']
            self.refresh_token = data['data']['refreshToken']
            return True , self.auth_token
        
        except Exception as e:
            self.logger.error(f"Error during authentication: {e}")
            return False

    def fetch_feed_token(self):
        if not self.auth_token:
            self.logger.error("Authentication token is missing. Please authenticate first.")
            return None
        
        try:
            self.feed_token = self.smart_api.getfeedToken()
            print(self.feed_token)
            return self.feed_token
        except Exception as e:
            self.logger.error(f"Error fetching feed token: {e}")
            return None

    def fetch_user_profile(self):
        if not self.refresh_token:
            self.logger.error("Refresh token is missing. Please authenticate first.")
            return None
        
        try:
            res = self.smart_api.getProfile(self.refresh_token)
            self.smart_api.generateToken(self.refresh_token)
            self.exchanges = res['data']['exchanges']
            return self.exchanges
        except Exception as e:
            self.logger.error(f"Error fetching user profile: {e}")
            return None

    def fetch_historical_data(self, exchange, symbol_token, interval, from_date, to_date):
        try:
            historic_param = {
                "exchange": exchange,
                "symboltoken": symbol_token,
                "interval": interval,
                "fromdate": from_date,
                "todate": to_date
            }

            # Fetch historical data from API
            hist = self.smart_api.getCandleData(historic_param)

            # Check if hist and hist['data'] exist and are valid
            if hist and 'data' in hist:
                return hist['data']
            else:
                logger.warning(f"No data found for symbol token {symbol_token} in the given date range.")
                return None
        except Exception as e:
            logger.exception(f"Historic API call failed for token {symbol_token}: {e}")
            return None
        


