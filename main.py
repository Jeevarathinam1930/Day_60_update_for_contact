from flask import Flask,render_template,request
import requests
import os
import smtplib
app=Flask(__name__)
contact_password=os.environ.get('password')
posts=requests.get(url="https://api.npoint.io/af9c08244987ed6436b8").json()
@app.route('/')
@app.route('/index.html')
def home_page():
    return render_template("index.html",all_posts=posts)
@app.route('/about.html')
def about_page():
    return render_template("about.html")
@app.route('/contact',methods=['POST','GET'])
def contact_page():
    message="none"
    if request.method == "POST":
        data = request.form
        content=f"Name:{data["username"]}\nEmail:{data["email"]}\nPhone:{data["phone_number"]}\nMessage:{data["message"]}"
        for_email_content=f"Subject: New person has sent you some message\n\n{content}"
        connection=smtplib.SMTP(os.environ.get('smtp_address'))
        connection.starttls()
        connection.login(user=os.environ.get('user_address'),password=contact_password)
        connection.sendmail(from_addr=os.environ.get('user_address'),to_addrs=os.environ.get('receiver_add'),msg=for_email_content.encode("UTF-8"))
        message="Successfully sent your message"
    return render_template("contact.html",contact_message=message)
@app.route('/post/<int:index>')
def show_post(index):
    found=None
    for blog_post in posts:
        if blog_post["id"]==index:
            found=blog_post
    return render_template("post.html",blog=found)
if __name__ =="__main__":
    app.run(debug=True)
