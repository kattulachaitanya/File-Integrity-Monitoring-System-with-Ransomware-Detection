MONITOR_PATH = "C:\\Users\\kattu\\Documents\\FIM_Test_folder"

MODIFICATION_THRESHOLD = 5
TIME_WINDOW = 10
ENTROPY_THRESHOLD = 7.5

DASHBOARD_ENABLED = True
DASHBOARD_HOST = "127.0.0.1"
DASHBOARD_PORT = 5000

SUSPICIOUS_EXTENSIONS = [
    # Generic
    ".locked", ".encrypted", ".crypt", ".enc", ".cry", ".cipher",

    # STOP/Djvu variants
    ".djvu", ".djvuq", ".udjvu",

    # LockBit
    ".lockbit", ".lockbit2", ".lockbit3",

    # WannaCry
    ".wncry", ".wcry", ".wncryt",

    # Ryuk
    ".ryk",

    # Conti
    ".conti",

    # REvil / Sodinokibi
    ".revil", ".sodinokibi",

    # BlackCat / ALPHV
    ".alphv", ".blackcat",

    # Hive
    ".hive",

    # Clop
    ".clop",

    # Medusa
    ".medusa",

    # Generic campaign-style
    ".decrypt", ".restore", ".recovery"
]

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Azxcvv@1996",
    "database": "fim_db"
}