from flask import Flask, request,render_template,redirect,session

from db_config import get_database_connection

#create Flask application

app = Flask(__name__)
app.secrete_key = 'student_task_manager'

app.secret_key = 'student_task_manager'

# Login Page
@app.route('/login',methods=['GET','POST'])
def login():

  if request.method == 'POST':

    username = request.form['username']
    password = request.form['password']

    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # query
    query= """
      SELECT * FROM users
      WHERE username = %s AND password =%s
    """

    cursor.execute(query,(username,password))

    user = cursor.fetchone()

    cursor.close()

    connection.close()

    # check if user is authenticated

    if user:

      session['user_id']= user =['user_id']
      session['full_naame']= user=['full_name']

      # if user present in session redirect to the dashboard
      return redirect('/')

    else:

      return render_template(
        'login.html',
        error='Invalid Username and Password'
      )
    
  return render_template(
    'login.html',
    error=None
  )

# Logout route

@app.route('/logout')
def logout():

  session.clear()

  return redirect('/login')

#Dashboard (home page) 
@app.route('/')
def home(): 
    # check user login
    if 'user_id' not in session:

      return redirect('/login')
    
    # Create database connection
    connection = get_database_connection()

    #create cursor object
    cursor = connection.cursor()

    # -----------------------------------
    # total students
    # ----------------------------------

    cursor.execute("SELECT COUNT(*) FROM students")

    total_students = cursor.fetchone()[0]

    # ---------------------------------
    # Total Tasks
    # ---------------------------------

    cursor.execute("SELECT COUNT(*) FROM tasks")

    total_tasks = cursor.fetchone()[0]

     # ---------------------------------
     # Total attendance assignment
     # ---------------------------------
    
    cursor.execute("SELECT COUNT(*) FROM attendance")

    total_attendance = cursor.fetchone()[0]
    

     # ---------------------------------
     # Total Task Assignments
     # ---------------------------------
    
    cursor.execute("SELECT COUNT(*) FROM student_tasks")
    
    total_assignments = cursor.fetchone()[0]

    #close connection
    cursor.close()

    connection.close()

    #load dashboard page
    return render_template(
        'index.html',
        Total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments

    )
                                    
# Add Students Page
@app.route('/add_student/',methods =['GET','POST'])
def add_student():

# check user login
 if 'user_id' not in session:
  
    return redirect('/login')
      

  # Create database connection
 connection = get_database_connection()

 # Create cursor object
 cursor = connection.cursor(dictionary=True)

 
 if request.method == 'POST':   
         
   #Get form data
   first_name = request.form['first_name']
   last_name = request.form['last_name']
   gender = request.form['gender']
   mobile_number = request.form['mobile_number']
   email = request.form['email']
   course_name = request.form['course_name']

   #Sql insert query to add student
   query = """
     INSERT INTO students
      (
        first_name,
        last_name,
        gender,
        mobile_number,
        email,
        course_name,
        admission_date
      )
      VALUES
      (%s,%s,%s,%s,%s,%s, CURDATE())
    """
    #Execute query (RUN)
   cursor.execute(
   query,
    (
      first_name,
      last_name,
      gender,
      mobile_number,
      email,
      course_name
    )
    )

    #SAVE Changes
   connection.commit()

    # Close Connetion
   cursor.close()

   connection.close()

    # Redirect to students list page
   return redirect('/students')
  
 #Load page
 return render_template('add_student.html')

# students List Page
@app.route('/students')
def students():

  # check user login
     if 'user_id' not in session:
     
      return redirect('/login')
         

  #Create database connection
     connection = get_database_connection()

  #Create cursor object
     cursor = connection.cursor(dictionary=True)

  #SQL query to fetch all students 
     query="""
     SELECT * FROM students ORDER BY student_id DESC
     """
  #Execute query
     cursor.execute(query)

   #Fetch All Students 
     student_list = cursor.fetchall()

  #Close connection 
     cursor.close()

     connection.close()

  #Send data to HTML page 
     return render_template(
      'students.html',
      students=student_list)

#Edit student Page
@app.route('/edit_student/<int:student_id>',methods=['GET','POST' ])
def edit_student(student_id):

  # check user login
  if 'user_id' not in session:
  
    return redirect('/login')
      

  # Create database connection
  connection = get_database_connection()

  # Create cursor object
  cursor = connection.cursor(dictionary=True)

  #Check form submission 
  if request.method == 'POST':

    #Get form data
    first_name = request.form['first_name']
    last_name = request.form['last_name']
    gender = request.form['gender']
    mobile_number = request.form['mobile_number']
    email = request.form['email']
    course_name = request.form['course_name']

    # SQL update query
    query = """
      UPDATE students
      SET
        first_name = %s,
        last_name = %s,
        gender = %s,
        mobile_number = %s,
        email = %s,
        course_name = %s
      WHERE student_id = %s
    """  

    #Execute query 
    cursor.execute(
      query,
      (
       first_name,
       last_name,
       gender,
       mobile_number,
       email,
       course_name,
       student_id
      )
    )

    # Save changes
    connection.commit()

    #Close connection
    cursor.close()
    connection.close()

    #Redirect to students list
    return redirect('/students')

  # Fetch existing student data 
  query = """
    SELECT * FROM students
    WHERE student_id = %s
  """

  cursor.execute(query,(student_id,))

  # Fetch single student
  student = cursor.fetchone()

  # Close connection
  cursor.close()
  connection.close()

  return render_template(
    'edit_student.html',
    student = student
  )


# Delete Students Route 
@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):

  # check user login
  if 'user_id' not in session:
  
    return redirect('/login')
      

  # Create database connection 
  connection = get_database_connection()

  # Create cursor object
  cursor = connection.cursor(dictionary=True)

  # SQL delete query
  query = """
    DELETE FROM students
    WHERE student_id = %s
  """ 

  cursor.execute(query,(student_id,))

  #save changes
  connection.commit()

  cursor.close()
  connection.close()

  return redirect('/students')


# Attendance Page
@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

  # check user login
    if 'user_id' not in session:
    
      return redirect('/login')
        

    # Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Save attendance details from the attendance form
    if request.method == 'POST':

      # Get form data
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remark = request.form['remark']

        # SQL insert query
        query = """
        INSERT INTO attendance
          (
            student_id,
            attendance_date,
            attendance_status,
            remark
          )
        VALUES
        (%s, %s, %s, %s)
        """

        # Execute query
        cursor.execute(
          query,
          (
            student_id,
            attendance_date,
            attendance_status,
            remark
          )
        )

        # save changes
        connection.commit()

        # redirect to attendance page
        return redirect('/attendance') 

    # Fetch all students
    query = """
      SELECT * FROM students
      ORDER BY first_name ASC
    """

    cursor.execute(query)

    # Fetch students
    student_list = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()

    # Load Page
    return render_template(
      'attendance.html',
      students=student_list)
    


# Attendance Report Page
@app.route('/attendance_report')
def attendance_report():
    
    # check user login
    if 'user_id' not in session:

      return redirect('/login')
    

    

  # Create database connection
    connection = get_database_connection()

  # create cursor object
    cursor = connection.cursor(dictionary=True)

 # SQL query with inner join
    query = """
    SELECT 

      attendance.attendance_id,
      attendance.attendance_date,
      attendance.attendance_status,
      attendance.remarks,

      students.first_name,
      students.last_name,
      students.course_name
        
      FROM attendance

      INNER JOIN students
        ON attendance.student_id = students.student_id

        ORDER BY attendance.attendance_id DESC
    """

    cursor.execute(query)

    # Fetch attendance records
    attendance_list = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
      'attendance_report.html',
      attendance_records=attendance_list
    )
 
#Add Task Page
@app.route('/add_task', methods=['GET', 'POST'])
def add_task():

# check user login
 if 'user_id' not in session:
 
    return redirect('/login')
     


# Save task
 if request.method == 'POST':

   # Get form data
    task_name = request.form['task_name']
    task_description = request.form['task_description']
    due_date = request.form['due_date']
    maximum_marks = request.form['maximum_marks']

    # create database connection
    connection = get_database_connection()

    # create cursor object
    cursor = connection.cursor()

    # SQL INSERT query
    query = """
      INSERT INTO tasks
      (
        task_name,
        task_description,
        due_date,
        maximum_marks
      )
      VALUES
      (%s, %s, %s, %s)
    """

    # execute query
    cursor.execute(
     query,
      (
        task_name,
        task_description,
        due_date,
        maximum_marks
      )
    )

    # save changes
    connection.commit()

    # close connection
    cursor.close()

    connection.close()

    return redirect('/tasks')

 return render_template('add_task.html')
 #Task List Page
@app.route('/tasks')
def tasks():

 # check user login
 if 'user_id' not in session:
 
    return redirect('/login')
     


 # Create database connection
 connection = get_database_connection()

 # create cursor object
 cursor = connection.cursor(dictionary=True)

 # SQL query to retrieve all tasks
 query = """
  SELECT * FROM tasks
  ORDER BY task_id DESC
 """

 cursor.execute(query)

 # Fetch tasks list 
 task_list = cursor.fetchall()

 # close connection
 cursor.close()

 connection.close()

# Load page
 return render_template(
  'tasks.html',
  tasks=task_list
) 

# Assign task to student
@app.route('/assign_task',methods=['GET','POST'])
def assign_task():

  # check user login
  if 'user_id' not in session:
  
    return redirect('/login')
      

  # create database connection
  connection = get_database_connection()

  # cursor object
  cursor= connection.cursor(dictionary=True)

  # Save Assignments
  if request.method == 'POST':

    #Get form data
    student_id = request.form['student_id']
    task_id = request.form['task_id']
    submission_status = request.form['submission_status']
    mark_obtained = request.form['mark_obtained']
    remark = request.form['remark']

    # SQL INSERT query
    query = """
      INSERT INTO student_tasks
      (
        student_id,
        task_id,
        submission_status,
        mark_obtained,
        remark,
        submission_date
      )
      VALUES
      (%s,%s,%s,%s,%s, CURDATE())
    """

    cursor.execute(
      query,
      (
        student_id,
        task_id,
        submission_status,
        mark_obtained,
        remark
      )
    )

    # Save changes
    connection.commit()

    # Redirect page to the student tasks Report page
    return redirect('/student_tasks')

 # Fetch students list  
  cursor.execute("""
    SELECT * FROM students
    ORDER BY first_name ASC

  """)

  student_list= cursor.fetchall()

  # Fetch Task list
  cursor.execute("""
   SELECT * FROM tasks
   ORDER BY task_name ASC
  """)

  task_list = cursor.fetchall()

  #close connection
  cursor.close()

  connection.close()

  # Load page
  return render_template(
    'assign_task.html',
    students = student_list,
    tasks = task_list
  )  
  

# Student Task Report Page
@app.route('/student_tasks')
def student_tasks():

  # check user login
  if 'user_id' not in session:
  
    return redirect('/login')
      

  # Create database connection
  connection= get_database_connection()

  # cursor object
  cursor= connection.cursor(dictionary=True)

  # SQL query with multiple joins
  query = """
    SELECT 

      student_tasks.student_task_id,
      student_tasks.submission_status,
      student_tasks.mark_obtained,
      student_tasks.submission_date,
      student_tasks.remark,

      students.first_name,
      students.last_name,

      tasks.task_name,
      tasks.maximum_marks

    From student_tasks

    INNER JOIN students
      ON student_tasks.student_id = students.student_id

    INNER JOIN tasks
      ON student_tasks.task_id = tasks.task_id

    ORDER BY student_tasks.student_task_id DESC    

  """

  cursor.execute(query)

  # Fetch records
  task_records = cursor.fetchall()

  # Close connection
  cursor.close()

  connection.close()

  # Load page
  return render_template(
    'student_task.html',
    task_records = task_records
  )


# Attendance summary Report
@app.route('/attendance_summary')
def attendance_summary():

  # check user login
  if 'user_id' not in session:
  
    return redirect('/login')
      

  # create database connection
  connection = get_database_connection()

  # create cursor object
  cursor = connection.cursor(dictionary=True)

  # SQL query with conditional statement and aggregate funtions
  query = """
      SELECT

          attendance_date,

          COUNT(attendance_id) AS total_records,

          SUM(
              CASE
                 WHEN attendance_status = 'present'
                 THEN 1
                 ELSE 0  
              END          
          ) AS total_present,

          SUM(
              CASE
                  WHEN attendance_status = 'Absent'
                  THEN 1
                  ELSE 0
              END
          ) AS total_absent,

          SUM(    
              CASE
                  WHEN attendance_status = 'Leave'
                  THEN 1
                  ELSE 0
              END
          ) AS total_leave

   FROM attendance

   GROUP BY attendance_date

   ORDER BY attendance_date DESC       
  
  """

  # RUN query
  cursor.execute(query)

  # Fetch attendance summary records
  attendance_summary_records = cursor.fetchall()

  # close connection
  cursor.close()
  connection.close()

  return render_template(
                          
  'attendance_summary.html',
  attendance_summary_records=attendance_summary_records

  )

@app.route('/performance_report')
def performance_report():

    # check user login
    if 'user_id' not in session:
    
          return redirect('/login')
        
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """ 
        SELECT
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_tasks.student_task_id) AS total_tasks,
            SUM(student_tasks.mark_obtained) AS total_marks,
            AVG(student_tasks.mark_obtained) AS average_marks,

            SUM(
                CASE
                    WHEN student_tasks.submission_status = 'submitted'
                    THEN 1
                    ELSE 0
                END
            ) AS submitted_tasks

        FROM students

        LEFT JOIN student_tasks
            ON students.student_id = student_tasks.student_id

        GROUP BY
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
    """
    cursor.execute(query)
    performance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )
    
if __name__ =='__main__':
    
 # Run the Flask appliction
  app.run(debug=True)