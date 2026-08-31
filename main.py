from pyscript import document

name = "Damien"  # str
age = 15  # int
height1 = 172.72  # float
countries_to_visit = ["France", "Japan", "Vietnam"]  # list
student_type = True  # bool
dictionary = {"colors": "Blue", "car_brand": "Audi", "shoe_size": 44, "best_friend": "Lemons"}  # dict
favorite_fruits = {"Orange", "Banana", "Apple", "Mangosteen", "Tamarind"}  # set
days_of_the_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")  # tuple

output = f"""

<p> Name <br><br> = {name}</p>
<br>
<p> Age <br><br> = {age}</p>
<br>
<p> Height <br><br> = {height1}</p>
<br>
<p> Countries <br><br> = {countries_to_visit}</p>
<br>
<p> Student type <br><br> = {student_type}</p>
<br>
<p> Dictionary <br><br> = {dictionary}</p>
<br>
<p> Favorite fruits <br><br> = {favorite_fruits}</p>
<br>
<p> Days of the week <br><br> = {days_of_the_week}</p>
"""

document.querySelector("#output").innerHTML = output