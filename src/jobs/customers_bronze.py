import sys 
from datetime import datetime 
from awsglue.utils import getResolvedOptions
from pyspark.sql import SparkSession
from pyspark.sql import SparkContext 
from pyspark.sql import functions as F 
from awsglue.context import GlueContext
from awsglue.job import job 
from src.transformations.read_functions import read_table_s3


def main ():
    
    args = getResolvedOptions(sys.argv,
                              
       [ "JOB_NAME",
        "SOURCE_PATH",
        "TARGET_PATH" ]
    )
    
    SC = SparkContext.getOrCreate()
    glue_context = GlueContext(SC)
    Spark = glue_context.spark_session
    
    job = job(glue_context)
    job.init(args["JOB_NAME"],args)
    
    try:
        
        customers_df = read_table_s3(format="parquet",
                                     path="s3://company-datalake/bronze/customers/"
                                     
                                     )
        
        
    except:
        raise ValueError
    
if __name__ == "main":
    main()
    
