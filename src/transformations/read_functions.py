from pyspark.sql import functions as F 
from pyspark.sql import SparkSession,DataFrame
from awsglue.context import GlueContext

def read_table_catalog_aws (spark:SparkSession,
                       glue_context: GlueContext
                       database:str,
                       table: str
                       ):
    
    return glue_context.create_data_frame.from_catalog(database:database,table:table)


def read_table_s3 (spark:SparkSession,
                   format:str,
                   path:str):
    return spark.read.table.format(format).load(path)