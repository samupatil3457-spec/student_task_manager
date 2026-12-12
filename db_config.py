import mysql.connector

# Database Connection Details
def get_database_connection():

    connection = mysql.connector.connect(

    host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user =  "3uttRRmiYfMAcJX.root",
    password = "ZEviGnGdU3bxmKHA",
    database = "student_task_maneger",
    port="4000"
    )

    return connection