import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect (
        host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
        user='4S3oWJTQJSd3sJm.root',
        password='uLJhpttq3D6uSk92',
        database='student_task_manager',
        port=4000
    )
    return connection




#def get_database_connection():
  #  connection = mysql.connector.connect(
   #     host='localhost',
   #     user='root',
    #    password='Kedar@02',
     #   database='student_task_manager'
   # )#
   # return connection