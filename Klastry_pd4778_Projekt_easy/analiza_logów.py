from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract, col

# Inicjalizacja Spark
spark = SparkSession.builder.appName("PromJetLogAnalysis").getOrCreate()

# Ścieżka do pliku logów
log_file_path = "promjetDec2021.log"

# Wczytanie pliku jako DataFrame
logs_df = spark.read.text(log_file_path)

# Wyrażenia regularne do parsowania logów Apache/Nginx
ip_pattern = r'^(\S+)'                     # adres IP
status_pattern = r'"\s(\d{3})\s'           # kod statusu HTTP
user_pattern = r'^(\S+)'                   # użytkownik (tu uproszczenie = IP)

# Dodanie kolumn z parsowanych danych
logs_parsed = logs_df.select(
    regexp_extract('value', ip_pattern, 1).alias('ip'),
    regexp_extract('value', status_pattern, 1).alias('status_code'),
    regexp_extract('value', user_pattern, 1).alias('user_id')
)

# Liczba unikalnych użytkowników (na podstawie IP/user_id)
unique_users = logs_parsed.select("user_id").distinct().count()

# Najczęstsze kody statusu HTTP
status_counts = logs_parsed.groupBy("status_code").count().orderBy(col("count").desc())

print(f"Liczba unikalnych użytkowników (IP): {unique_users}")
print("Najczęstsze kody statusu HTTP:")
status_counts.show()

# Zatrzymanie Spark
spark.stop()
