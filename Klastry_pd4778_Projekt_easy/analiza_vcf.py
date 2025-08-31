from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Inicjalizacja Spark
spark = SparkSession.builder.appName("VCFAnalysis").getOrCreate()
spark.sparkContext.setLogLevel("WARN")  # ogranicza komunikaty logowania

vcf_path = "homo_sapiens-chr21.vcf"

# Wczytanie pliku VCF z pominięciem linii komentarzy
vcf_df = spark.read.csv(vcf_path, sep="\t", comment="#", header=False)

# Sprawdzenie liczby kolumn w pierwszym wierszu
num_cols = len(vcf_df.columns)

# Standardowe kolumny VCF
standard_cols = ["CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT", "SAMPLE"]

# Dopasowanie nazw kolumn do liczby rzeczywiście wczytanych kolumn
vcf_df = vcf_df.toDF(*standard_cols[:num_cols])

# Filtrowanie mutacji SNP (REF i ALT długość 1)
snp_df = vcf_df.filter(
    (col("REF").rlike("^[ACGT]$")) & 
    (col("ALT").rlike("^[ACGT]$"))
)

snp_count = snp_df.count()
print(f"Liczba mutacji SNP w pliku: {snp_count}")

spark.stop()
