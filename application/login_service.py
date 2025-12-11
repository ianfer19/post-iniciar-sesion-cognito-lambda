from domain.exceptions import DomainValidationError
from utils.logger import get_logger

logger = get_logger(__name__)

class LoginService:

    def __init__(self, cognito_repo):
        self.cognito_repo = cognito_repo

    def login(self, payload: dict):
        logger.info("Executing login service...")

        username = payload.get("username", "").strip()
        password = payload.get("password", "").strip()

        if not username or not password:
            raise DomainValidationError("username and password are required")

        return self.cognito_repo.login_user(username, password)
