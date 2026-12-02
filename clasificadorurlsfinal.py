
class ClasificadorURLs:

    version = "1.0"

    dominios = {
        ".com": "Dominio comercial.",
        ".org": "Dominio organizativo.",
        ".edu": "Dominio educativo."
    }

    def __init__(self, url):
        self.url = url

    @classmethod
    def version_link(cls):
        return cls.version

    def verificar_https(self):
        return self.url.startswith("https://")

    def verificar_dominio(self):
        extension = self.url[-4:]
        resultado = self.dominios.get(
            extension,
            "Extension no valida."
        )
        return resultado

    def __str__(self):
        return self.url

if __name__ == "__main__":

    import sqlite3

    conexion = sqlite3.connect("clasificadorurls.db")
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS historial (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    https TEXT NOT NULL,
    dominio TEXT NOT NULL
)
""")

    cursor.execute("""
    DELETE FROM historial
    WHERE id NOT IN (
    SELECT MIN(id)
    FROM historial
    GROUP BY url
)
""")

    cursor.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS indice_url
    ON historial(url)
""")

    conexion.commit()

    continuar = True

    while continuar:

        link = input("\nIntroduzca una direccion web (o escriba salir): ")

        if link.lower() == "salir":
            break

        clasificador = ClasificadorURLs(link)

        usa_https = clasificador.verificar_https()
        tipo_dominio = clasificador.verificar_dominio()

        cursor.execute(
            "INSERT OR IGNORE INTO historial (url, https, dominio) VALUES (?, ?, ?)",
            (link, str(usa_https), tipo_dominio)
        )

        print("\nURL:", clasificador)

        if usa_https:
            print("Utiliza HTTPS.")
        else:
            print("No utiliza HTTPS.")

        print(tipo_dominio)

        conexion.commit()

    cursor.execute("""
SELECT url, COUNT(*)
FROM historial
GROUP BY url
HAVING COUNT(*) > 1
""")

    registros = cursor.fetchall()

    for registro in registros:
        print(registro)

    conexion.close()




