from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
   name = request.form.get('name')
   email = request.form.get('email')
   phone = request.form.get('phone')
   summary = request.form.get('summary')

   return render_template('resume_preview.html',
                        name=name,       # Pass the name variable to the template
                        email=email,     # Pass the email variable
                        phone=phone,     # Pass the phone variable
                        summary=summary) # Pass the summary variable
    
if __name__ =='__main__':
 app.run(debug=True)