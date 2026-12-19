import argparse
import getpass
import ipaddress
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app.core.security import hash_pin
from app.database.session import engine
from app.auth.admin_sessions import SUPER_ADMIN_CODE, normalize_email
from app.master_module.catalog import MASTERS


def check_local_database(connection):
    address = connection.scalar(text("SELECT host(inet_server_addr())"))
    if not address or not ipaddress.ip_address(address).is_loopback:
        raise SystemExit("The database server must be on the loopback interface.")


def _advance_identity(connection, table, key):
    sequence = connection.scalar(text("SELECT pg_get_serial_sequence(:table, :key)"),
                                 {"table": f"public.{table}", "key": key})
    if sequence:
        connection.execute(text(f"""
            SELECT setval(CAST(:sequence AS regclass), highest_id, true)
            FROM (SELECT max({key}) AS highest_id FROM public.{table}) AS existing
            WHERE highest_id > COALESCE(pg_sequence_last_value(CAST(:sequence AS regclass)), 0)
        """), {"sequence": sequence})


def install():
    with engine.begin() as connection:
        check_local_database(connection)
        connection.exec_driver_sql(Path(__file__).with_name("schema.sql").read_text(encoding="utf-8"))
        for table, master in MASTERS.items():
            connection.exec_driver_sql(f"""
                CREATE OR REPLACE TRIGGER trg_{table}_updated_at
                BEFORE UPDATE ON public.{table}
                FOR EACH ROW EXECUTE FUNCTION public.bump_master_updated_at()
            """)
            _advance_identity(connection, table, master.key)
    print("Master administration tables are ready.")


def provision(email, name):
    password = getpass.getpass("Password (at least 12 characters): ")
    if not 12 <= len(password) <= 256 or getpass.getpass("Confirm password: ") != password:
        raise SystemExit("Passwords must match and be 12–256 characters long.")
    try:
        with engine.begin() as connection:
            check_local_database(connection)
            admin_id = connection.scalar(
                text("""
                    INSERT INTO public.master_admin_account (email, account_name, password_hash, role_id)
                    SELECT :email, :name, :password_hash, role_id
                    FROM public.role_master
                    WHERE role_code = :role_code AND is_active
                    RETURNING admin_id
                """),
                {"email": email, "name": name, "password_hash": hash_pin(password),
                 "role_code": SUPER_ADMIN_CODE},
            )
            if admin_id is None:
                raise SystemExit("An active SUPER_ADMIN role was not found.")
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23505":
            raise SystemExit("A master administration account already uses this email.") from None
        raise
    print("Super Admin account created.")


def main():
    parser = argparse.ArgumentParser(description="Set up master management in local PostgreSQL.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("install")
    admin = commands.add_parser("provision-admin")
    admin.add_argument("--email", required=True)
    admin.add_argument("--name", required=True)
    args = parser.parse_args()
    if engine.url.host not in {"localhost", "127.0.0.1", "::1"}:
        parser.error("Configure a loopback database host before running master setup.")
    if args.command == "install":
        install()
        return
    email = normalize_email(args.email)
    name = args.name.strip()
    if not email or not 1 <= len(name) <= 150:
        parser.error("Enter a valid email address and an account name up to 150 characters.")
    provision(email, name)


if __name__ == "__main__":
    main()
