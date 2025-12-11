import boto3
from botocore.exceptions import ClientError
from domain.exceptions import CognitoError
from utils.logger import get_logger

logger = get_logger(__name__)

class CognitoRepository:

    def __init__(self, client_id):
        self.client = boto3.client("cognito-idp")
        self.client_id = client_id

    # signup_user(...)
    # confirm_user(...)

    def login_user(self, username: str, password: str):
        """
        Performs Cognito login using the USER_PASSWORD_AUTH flow.
        Login can be done using email because email alias is enabled.
        """
        try:
            logger.info(f"Authenticating user {username} in Cognito...")

            response = self.client.initiate_auth(
                ClientId=self.client_id,
                AuthFlow="USER_PASSWORD_AUTH",
                AuthParameters={
                    "USERNAME": username,
                    "PASSWORD": password
                }
            )

            logger.info("User successfully authenticated.")

            return {
                "access_token": response["AuthenticationResult"]["AccessToken"],
                "refresh_token": response["AuthenticationResult"]["RefreshToken"],
                "id_token": response["AuthenticationResult"]["IdToken"],
                "token_type": response["AuthenticationResult"]["TokenType"],
                "expires_in": response["AuthenticationResult"]["ExpiresIn"],
            }

        except ClientError as e:
            logger.error(f"Cognito login error: {str(e)}")
            raise CognitoError(e.response["Error"]["Message"])
