import json
import os
from application.login_service import LoginService
from infrastructure.cognito_repository import CognitoRepository
from domain.exceptions import DomainValidationError, CognitoError
from utils.response import success, error
from utils.logger import get_logger

logger = get_logger(__name__)

CLIENT_ID = os.environ["CLIENT_ID"]

cognito_repo = CognitoRepository(CLIENT_ID)
login_service = LoginService(cognito_repo)

def lambda_handler(event, context):
    logger.info("Login Lambda invoked")

    try:
        raw_body = event.get("body", "{}")
        logger.info(f"Raw body: {raw_body}")

        body = json.loads(raw_body or "{}")

        result = login_service.login(body)
        return success(result, 200)

    except DomainValidationError as e:
        return error(str(e), 400)

    except CognitoError as e:
        return error(str(e), 400)

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return error("Internal server error", 500)
