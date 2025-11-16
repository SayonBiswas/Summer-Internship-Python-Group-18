## Team 18
Our team has tried to make an api based on the concept of FastApi and tried to make a portal out of the concept to handle different operations like user registration, user login, announcement and lost and found. This has been a wonderful experience as we have ought to learn new concepts and new services like FastApi, SQLite Alchemy and Python with its different operation, uses and application. 

Our team consists of the following members:


**1. Sneha Biswal, 24BCSI95, cse.24bcsi@silicon.ac.in,**
     
**2. Deepa Kumari, 24BECI51, ece.24beci51@silicon.ac.in,**
     
**3. Sarah Siddiqui, KIIT-1, sarahsiddiqui9205@gmail.com,**

**4. Ayusman Prusty, 24BEED58, eee.24beed58@silicon.ac.in,**
     
**5. Sayon Biswas, 24BCSE96, cse.24bcse96@silicon.ac.in**


------------------------------------------------------------------------------------------------------------------------------------------------------------------

The role and responsibility and the work done by each of the members is discussed below:

## 1st Function:
Done by: **Sneha Biswal**, SIC: **24BCSI95**

**GET /lostfound** is the first function.
This feature is accessible to all users. It fetches and returns a list of all lost and found items. The data includes details like title, description, status (lost/found), and the time it was added.

_**Module/Function Performed**_:
To let users view all lost and found records, the GET /lostfound route was created. It retrieves all entries from the database in reverse chronological order.

_**Resources/Tools Used**_:
FastAPI for route creation, SQLAlchemy for database access, and Pydantic for response schema.

_**Depends**_:
Depends(get_db) is used for handling the database session.

_**HTTPException**_:
Not used in this function as it simply returns a list of available records.

_**Difficulties and Solution**_:
One difficulty was understanding how SQLAlchemy queries are converted to Pydantic response models, especially when returning a list of records. Another was making sure the ordering worked properly for recently added entries. These were resolved through reading examples and testing the route output.

_**Answer**_:
Check the FastAPI documentation and test the route using Swagger UI.


-------------------------------------------------------------------------------------------------------------------------------------------------------------------


## 2nd function: 
Done by:- **Deepa Kumari** , SIC:- **24beci51**

**GET /admin/lostfound/{id}/get** is the second function.This feature is for admin users only.
It retrieves a specific lost or found item using its ID. The function includes error handling, SQLAlchemy filters, and route parameters.

_**Module/Function Performed**_: To allow administrators to retrieve a particular lost and found item by ID, the GET /admin/lostfound/{id}/get route was created.

_**Resources/Tools Used**_: For route definition, use FastAPI. For database querying, use SQLAlchemy.

_**Depends**_: enforce admin access and inject the database session. 

_**HTTPException**_: manage errors smoothly.

_**Difficulties and Solutions**_: The challenge is understanding how path parameters ({id}) work in FastAPI.

_**Answer**_: Check the FastAPI documentation and test the route with different IDs.


------------------------------------------------------------------------------------------------------------------------------------------------------------------


## 3rd function 
Done by : **Ayusman Prusty**, SIC : **24beed58**

Here is the explanation of the `create_lost_and_found` function, well-detailed for presentation in a report or documentation.
The function is intended to **add a new lost-and-found record** into a database with the use of FastAPI and SQLAlchemy. It is part of a backend system, probably for tracking items lost or found.

#### **Function Definition**

```python
def create_lost_and_found(
payload: lostandfound,
```
db: Session = Depends(get_db),
current_user: User = Depends(require_admin)
)
```

* **`payload: lostandfound`**: This is the input data coming from the client (likely a POST request). It must match the `lostandfound` Pydantic schema and includes fields like `title`, `description`, and `is_found`.
* **`db: Session = Depends(get_db)`**: A database session is injected using FastAPI’s dependency system. The `get_db()` function manages the session lifecycle.
* `current_user: User = Depends(require_admin)`: The function needs the current user to be authenticated and be an admin, as enforced by the `require_admin` dependency.

#### **Process Logic**

```python
lost_found = LostFoundItem(
title=payload.title,
description=payload.description,
is_found=payload.is_found,
created_by=current_user.id
)
```

* A `LostFoundItem` model instance is created with the data from the `payload`.
* The `created_by` attribute is set to the ID of the current admin user, creating an association between the record and its creator.

```python
db.add(lost_found)
db.commit()
db.refresh(lost_found)
```

* **`db.add(lost_found)`**: The new object is added to the database session.
* **`db.commit()`**: The session is committed to actually store the new record in the database.
* **`db.refresh(lost_found)`**: The database is queried again to update the instance with any auto-assigned fields, such as the ID.


#### **Return Value**

```python
return {"message": "Lost and found created", "id": lost_found.id}

* Returns a JSON response with a success message and the ID of the created record.

HTTP exception : from fastapi import HTTPException

try:
    db.add(lost_found)
    db.commit()
    db.refresh(lost_found)
except Exception as e:
    db.rollback()
    raise HTTPException(status_code=500, detail="Database error")
```

_**CHALLENGES FACED**_ :

1: No DB error handling

2: No duplicate issues

_**SOLUTION**_ :

1: Use try-except + rollback + HTTPException

2: Check existing items before insert


------------------------------------------------------------------------------------------------------------------------------------------------------------------


## 4th Function

Done by: **Sarah Siddiqui** , ID: **KIIT01**

**DELETE /admin/lostfound/{id}/delete** is an admin-only feature that deletes a specific lost and found item based on its ID. This helps in maintaining the database by removing outdated or incorrect entries.

_**Module/Function Performed**_:
To allow administrators to manage records, the DELETE /admin/lostfound/{id}/delete route was created. It checks if the item exists in the database, and if found, deletes it and commits the change. If not found, it raises a 404 error.

_**Resources/Tools Used**_:
FastAPI was used for route creation, SQLAlchemy for database operations like querying and deleting, and HTTPException for error handling. Authorization was enforced using a custom require_admin dependency.

_**Depends**_:

Depends(get_db) is used to manage the database session.

Depends(require_admin) ensures only admins can perform this action.

_**HTTPException**_:
Used to raise a 404 error if the item with the given ID does not exist in the database.

_**Difficulties and Solution**-:
One challenge was handling the case when a record doesn’t exist and ensuring the app responds correctly using HTTPException. Another difficulty was understanding how role-based access (require_admin) restricts access. These were resolved by exploring FastAPI’s dependency injection system, testing various scenarios, and using Swagger UI to verify route behavior


-------------------------------------------------------------------------------------------------------------------------------------------------------------------


## 5th function:
Done by:- **Sayon Biswas**, SIC: **24BCSE96**

My contribution included two different features of the Silicon Campus Hub portal which included a feature update of having an password validator in the users.py which will check whether the given passoword is valid or not checking certain parameters and searching an announcement with the help of id. The details of my work is given below:

1. The first feature of my contribution is **"GET /admin/announcements/{id}/get"**, which is only for admin users. It helps retrieve a specific announcement by its    ID from the database. If the announcement is not found, an error message is shown.

   _**Purpose**_: This route was created so that administrators can view a particular announcement by giving its ID.
   
   _**Tools Used**_: FastAPI was used to create the route, and SQLAlchemy was used to get data from the database.
   
   _**Depends**_: It uses special checks to make sure only admins can use this route, and also connects to the database.
   
   _**Error Handling**_: If no announcement is found for the given ID, a proper error message is returned.

   _**Challenges Faced**_: The tricky part was understanding how to get data using the ID in the URL. The solution was to read the FastAPI documentation and test the function with different IDs to see if it works properly.

2. The second function of my contribution is **"POST /register"**, which lets users create a new account. It checks if the username or email already exists and also checks if the password is strong enough. The parameters which are being checked for the passowrd to be strong is dicussed below:
      + password must have at least 8 characters,
      + including uppercase and lowercase letters,
      + a number, and
      + a special character.

   _**Purpose**_: This function makes sure that only strong and secure passwords are accepted and that no two users have the same username or email.
   
   _**Tools Used**_: FastAPI was used to create the register route, and basic Python logic was used to check password strength.
   
   _**Depends**_: It connects to the database to save the new user’s information.
   
   _**Error Handling**_: If the username or email already exists, or if the password is not strong, the user gets an error message.
   
   _**Challenges Faced**_: The hard part was checking all the password rules correctly. At first, the check didn’t work properly, but after testing and adjusting the logic, the problem was solved.

------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Conclusion:
With this, we can conclude that everyone made the project representable and tried very hard to complete it within the given timeline. Everyone enjoyed doing the project as it was a new topic to cover for a project and it made us comfortable with the services we have to make this api system or portal work properly.
