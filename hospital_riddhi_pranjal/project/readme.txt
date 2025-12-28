1. download and install python (3.X.X version) 
# set python path as installation time.

2. install Django:

cmd> pip install django==2.0.3
.......................................
# uninstall django

pip uninstall django

........................................
# verify instlatalition : 

cmd > django-admin

3. Install IDE for fast development.

download and install pycharm community version from jetbrains

4. create project:

file location cmd > django-admin startproject crudexample 

cmd > cd crudexample

create application:

cmd > py manage.py startapp employee
(at manage.py location )

run project:

cmd> py manage.py runserver 

# if py not work try "pyhton"

defaulr port is 8000

http://localhost:8000 
http://127.0.0.1:8000

you can specify other port here too like : py manage.py runserver 8888

.........................................
Project in Django

1. create project
	django-admin startproject myproject

2. creat application inside project
	py manage.py startapp testapp

3. create template folder inside main project (manage.py level)

4. create static folder inside main project (manage.py level)
    put here: css,js,images,videos,font,scss,bootstrep files,other any resources.

5. Now in settings.py ():
	
	1. add application to the project in INSTALLED_APP []
	2. add template folder path like 
		{
			TEMPLATES[
				'DIRS': [os.path.join(BASE_DIR,'templates')] 
			]
		}
	3. add static file folder path like 

		{	
			add below line anywere in settings.py

			STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
		}

6. define view functions inside views.py
	render view & template here mean
	view.py with dyanmaic data(data = {'data_key':somevalues }) which pass to html like <h1> {{data_key}} </h1>

7. define url pattern for our view function inside url.py

8. Write Model class inside model.py & register in admin.py

	- run makemigrations

	cmd> py manage.py makemigrations
		it generate molde class to sql files inside migration folder in our application

	- run migrate

	cmd> py manage.py migrate
		execute sql files internally and generate database along with tables (default 10 table for standard application like admin,sessions,auth,messages,etc..) 

	- register model to admin interface
		add model entry in admin.py

9. run server & send request

.......................................
# Test Database properly connected or not:

>py manage.py shell
	>>> from django.db import connection
	>>> c=connection.cursor()

if no error on this three command ,mean db connection is working fine.

# Model Class:
- responsible for database table
- each model having one database table (like - entity in spring Java)


makingmigrations:
	convert Model class to Sql code 
migrate: 
	Execute Sql code and create Database table

Note: 
Django create id filed for all tables by default as PK (Auto filed) we can verify it after makingmigarion from migrations foldel.


.............................................
# Show sql query after makingmigration:

model class:

model.py 
{

from django.db import models

class Employee(models.Model):
    eno = models.IntegerField()
    ename = models.CharField(max_length=60)
    esal = models.FloatField()
    eaddress = models.CharField(max_length=60)

}



cmd>py manage.py sqlmigrate app_name_here version_only_here

i.e
cmd>py manage.py sqlmigrate model1 0001

op:

CREATE TABLE "model1_employee" (
	"id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, 
	"eno" integer NOT NULL, 
	"ename" varchar(60) NOT NULL, 
	"esal" real NOT NULL, 
	"eaddress" varchar(60) NOT NULL);
COMMIT;
..........................................................
# How to launch admin application:
- In admin interface we can check our created tables
- We can perform CRUD for our tables

127.0.0.1/admin

User name & password require so first needs to create super user.

cmd> py manage.py createsuperuser

D:\projects\demos\modelproject1>py manage.py createsuperuser

Username (leave blank to use 'jarvis'): vimal
Email address: vimal@gmail.com
Password:*******
Password (again): *******
Superuser created successfully.



.......................................
Create moldes for practice:

	Job(posting,date,location,offersalary,location)

	Book(number,title,auther,publisheddate)

	Customer(name,accno,mailid,phoneno,age)
	...................................

Sqlight to Mysql:

create database in mysql : modeldb

settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'modeldb',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '3306'
    }
}

...................................
# Faker module:

- generate fake data and add in our databse.
- Dummy data for testing purpose 

install 
cmd > pip install faker

more details: video no :13 durga sir python class

.......................................

install mysql client:

pip install mysqlclient

pip install Pillow

pip install django-crispy-forms
	




