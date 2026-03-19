import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

def main():
    print("Connecting to odoo17...")
    try:
        conn = psycopg2.connect(dbname='odoo17', user='postgres', password='12345', host='localhost', port='5432')
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Connection failed: {e}")
        return

    try:
        cur.execute("CREATE USER odoo WITH SUPERUSER PASSWORD '12345';")
        print("Created user odoo.")
    except Exception as e:
        print(f"User check/create error: {e}")

    try:
        cur.execute("ALTER DATABASE odoo17 OWNER TO odoo;")
        print("Altered DB owner.")
    except Exception as e:
        print(f"Error altering db: {e}")

    cur.close()
    conn.close()
    print("Database fix complete!")

if __name__ == '__main__':
    main()
