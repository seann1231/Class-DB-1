from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="db_registra"
    )
    return conn

@app.route("/", methods=["GET", "POST"])
def register_student():
    message = ""

    if request.method == "POST":
        first_name = (request.form.get("first_name") or "").strip()
        last_name  = (request.form.get("last_name") or "").strip()
        birth_date = (request.form.get("birth_date") or "").strip()
        email      = (request.form.get("email") or "").strip()

        if not first_name or not last_name or not birth_date or not email:
            message = "Please fill in all fields."
        else:
            try:
                conn = get_db_connection()
                cursor = conn.cursor()

                sql = """
                    INSERT INTO tbl_student (first_name, last_name, birth_date, email)
                    VALUES (%s, %s, %s, %s)
                """
                cursor.execute(sql, (first_name, last_name, birth_date, email))
                conn.commit()

                message = "Student record saved successfully."

            except Exception as e:
                message = f"Error inserting record: {e}"

            finally:
                try:
                    cursor.close()
                    conn.close()
                except:
                    pass

    return render_template("student_form.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
