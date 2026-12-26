"""Create the first administrator: python -m app.commands.create_admin"""

import sys
from getpass import getpass

from sqlalchemy.exc import OperationalError, ProgrammingError

from app.core.passwords import PasswordRuleError
from app.db.session import SessionLocal
from app.modules.users.service import (
    UserError,
    administrator_exists,
    create_first_administrator,
)


def main() -> int:
    try:
        with SessionLocal() as db:
            if administrator_exists(db):
                raise UserError("An administrator already exists.")

            full_name = input("Full name: ")
            email = input("Email: ")
            password = getpass("Password (at least 10 characters, hidden as you type): ")
            if getpass("Password again: ") != password:
                raise UserError("The passwords do not match.")

            user = create_first_administrator(db, full_name, email, password)
            print(f"Administrator created: {user.email}")
            return 0
    except (UserError, PasswordRuleError) as error:
        message = str(error)
    except OperationalError:
        message = "Could not reach the database. Is Docker running?"
    except ProgrammingError:
        message = "The database is not set up yet. Run: alembic upgrade head"
    except (KeyboardInterrupt, EOFError):
        message = "Cancelled."

    print(f"No account was created. {message}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
