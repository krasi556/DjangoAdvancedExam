# Hire an IT 'Expert' 
### Let's put the **I** back in IT.

*A satirical Django job board for **humans** trying to prove they are still useful in a world that keeps asking AI to do everything.*

Our goal is to show you that you don't need AI.
....except in very rare cases, when it's us that need it.


## The idea behind the project

**Hire an IT 'Expert'** is a tongue-in-cheek take on the AI hype surrounding software development, the pressure to stay relevant, and the **wonderfully** unpredictable world of IT sector.


The company claims it wants to bring back what matters most: **people**. It presents its human IT experts, their skills, hourly rates and customer reviews while the little details tell a slightly different story. The top contributor has *definitely never used AI* nor is *AI*, unavailable employees are busy fixing things AI broke, and the company's supposedly honest reviews come with a little extra commentary of their own. The fun part comes when you try to delete an ***Employee***. 

The joke is not just in the copy. It is built into the application's behaviour: a missing candidate can leave **All-Mighty AI** as the top contributor, an employee marked unavailable gets a randomly selected excuse, and a new review gets a rating-dependent punchline added to it automatically. Also the About Us page tells everything you need to know. 

In other words: a recruitment website, a small workplace satire, and a very confident claim that this is all **100% human**. Allegedly.

## Where the satire lives
| Feature | What it does | The catch |
|---|---|---|
| **IT experts** | Browse professions, employee profiles, experience, skills, hourly rates and ratings. | The site insists its top contributor has *definitely never used AI*. |
| **The All-Mighty fallback** | Home page highlights the top-rated contributor when it exists. | With no rated candidates, the AI gets the spotlight instead(as usual). |
| **Availability status** | Employees can be marked as hired/unavailable. | Their status comes with an excuse, from fixing hallucinated imports to simply being lazy. |
| ** Honest reviews** | Leave, read, edit and delete employee reviews. | New reviews receive an extra randomly chosen punchline based on their rating. Transparency is important. |
| **Skills directory** | Add, search, filter and associate skills with employees. | The skills are real. The job requirements might not be. |
| **Sponsorship / Endorsements** | Invest your fictional money in an employee of your choice. | It changes nothing about their actual rating, but it does change how the company treats you. |
| **Membership tiers** | Users progress through Pleb, Super Sponsor, Inner Circle and No Lifer based on how much they've 'wasted'. | Higher tiers unlock extra permissions and access to a private Members area. |
| **Joining the team** | Create, edit and delete employee profiles through the application flow. | Applicants are warned about being ghosted for months and offered a very different career path, which they might actually prefer. |
| **Contact form** | Contact the company using the online contact form. | The company praises its 24/7 live chat so enthusiastically that it sometimes sounds like the chat is an employee. |

## What you can do
- Browse a paginated directory of IT professionals and open individual profiles.
- Navigate to Home, About, Contact, Employees, Join Us, Reviews and Skills sections.
- Check review counts, average ratings and rating-based text in the interface.
- Create, read, edit and delete reviews for employees.
- Add new skills and associate them with employee profiles.
- Browse the skills directory, search for skills and filter the results.
- Mark an employee as hired/unavailable to see the current-task excuse displayed on the profile.
- Create, edit and delete employee profiles.
- View professions, experience, biography, hourly rate, skills, availability and review ratings.
- Sponsor/endorse an employee and watch your membership tier change as your total 'wasted' grows up.
- Access a private members area, that's totally real, once you've reached a high enough tier, with extra management permissions over employees and reviews.
- Interact with a REST API for employee data, with authentication and permission-based access.
- Queue an automated welcome email upon registration using Celery and Redis, with Mailjet handling delivery when properly configured.
- View email-processing logs in a superuser-only page, including recipients, success/failure status, error messages and timestamps.

## Built with
- Python and Django for application logic, models, forms and views
- Django REST Framework for REST API development, authentication and permissions.
- Bootstrap 5 and custom CSS for layout and styling.
- SQLite by default, with PostgreSQL support.
- Celery and Redis for asynchronous email task processing.
- Honcho and Procfile for running the web application and Celery worker as separate processes.
- Cloudinary for employee profile photo and media storage.
- Mailjet for transactional email delivery.
- Gunicorn as the WSGI server and WhiteNoise for serving static files.
- Render for deployment and hosting.

## Project structure

```
├── Job_application_exam/       # Project settings, URLs and Celery configuration
├── accounts/                   # Custom user, profiles, registration, email tasks and logs
├── core/                       # Home, About, Contact and shared validation
├── employees/                  # Employee profiles, skills, forms, views and managers
├── members/                    # Memberships, endorsements and API functionality
├── reviews/                    # Reviews, ratings, forms and views
├── templates/                  # Shared layout and page templates
├── static/                     # CSS and other static assets
├── tests/                      # Automated tests
├── Procfile                    # Web and Celery worker process definitions
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## The main modules

- **`Employee`** — Stores employee profile information, including profession, experience, hourly rate, biography, photo, skills and availability.
- **`Skill`** — A uniquely named skill that can be added and associated with multiple employees.
- **`Review`** — Stores an author's review and rating for an employee, together with a creation timestamp.
- **`User / Profile (accounts)`** — A custom user model extended with a one-to-one profile holding the membership tier and total sponsored amount.
- **`Endorsement (members)`**  Connects sponsoring users to employees and records sponsorship activity, driving the membership tier system and the permissions it unlocks.
- **`EmailLog (accounts)`**  Records the result of each executed email task, including the recipient, whether Mailjet accepted the message, any error details and the creation timestamp. Email logs are accessible only to superusers.

Three custom Django groups **Super Sponsor**, **Inner Circle** and **No Lifer**  are created automatically through a data migration, each with distinct permissions over reviews and employees.

## Environment variables

The application uses environment variables for sensitive settings and external service configuration.

```env
SECRET_KEY=
DEBUG=True

DATABASE_URL=

MAILJET_API_KEY=
MAILJET_SECRET_KEY=
COMPANY_EMAIL=

CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_SECRET=
CLOUDINARY_API_KEY=

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0

EMAIL_TASKS_ENABLED=False


ALLOWED_HOSTS=
CSRF_TRUSTED_ORIGINS=
```

Do not commit your actual .env file or API credentials to the repository. Use .env.example as a reference when configuring your environment.

## Run it locally

Clone the repository:

```powershell
git clone https://github.com/krasi556/DjangoAdvancedExam.git
cd DjangoAdvancedExam
Copy-Item .env.example .env
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```
Configure the required environment variables, then run migrations:
```powershell
python manage.py migrate
python manage.py createsuperuser
```
Start the Django development server:
```powershell
python manage.py runserver
```
Then open http://127.0.0.1:8000/ in your browser.



## Running the Celery worker locally

Asynchronous email processing is disabled by default (`EMAIL_TASKS_ENABLED=False`). The Django application can run without Redis or a Celery worker when email tasks are disabled.

To test asynchronous email processing locally, follow these steps.

### 1. Start Redis

This example uses Docker Desktop to run Redis locally. Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/).

From the project root, create and start a Redis container:

```powershell
docker run -d --name django-redis -p 6379:6379 redis:8-alpine
```

This command downloads the Redis image if necessary and creates a container named `django-redis`.

To verify that Redis is running:

```powershell
docker ps
docker exec -it django-redis redis-cli ping
```

The expected response is:

```text
PONG
```

### 2. Enable email tasks

Set the following values in your `.env` file:

```env
EMAIL_TASKS_ENABLED=True

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0
```

The application must be restarted after changing `.env` so Django loads the updated settings.

### 3. Start the Django development server

From the project root, with the virtual environment activated, start it again:

```powershell
python manage.py runserver
```

Keep the server running in this terminal.

### 4. Start the Celery worker

Open a second terminal, navigate to the project root and activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the worker:

```powershell
celery -A Job_application_exam worker --loglevel=INFO --queues=emails --pool=solo --concurrency=1
```

The worker listens to the `emails` queue and processes tasks independently of the Django web server.

Keep this terminal open while testing.

### 5. Test email processing

Register a **new user** after Redis, the Django development server and the Celery worker are running.

When `EMAIL_TASKS_ENABLED=True`, the registration signal queues a welcome-email task through Celery.

You can monitor task execution in the Celery terminal.

### 6. Inspect email logs

Log in using a superuser account and open:

```text
http://127.0.0.1:8000/accounts/email-logs/
```

The page displays email task results, including the recipient, status, error details, and timestamp. Access is restricted to superusers.

**Note:** If Mailjet credentials are missing, the task will fail with a configuration error. If credentials are invalid or unauthorized, Mailjet will reject the API request with an authentication error. Both failures are recorded in the Email Logs page, allowing you to test Redis, Celery, and error logging without successfully delivering an email.

With valid Mailjet credentials, a successful status means Mailjet accepted the message, it does not guarantee delivery to the recipient's inbox.


## Running tests

Run the automated test suite with:

```bash
python manage.py test
```

## Deployment

The application is deployed on Render.

The root `Procfile` defines two separate processes:

- **web** — Runs the Django application through Gunicorn.
- **worker** — Runs the Celery worker responsible for processing asynchronous tasks.

Honcho starts both processes using:

```bash
honcho start
```

This allows the web application and Celery worker to run independently within the same Render service.
**Live site:** https://djangoadvancedexam.onrender.com/
**Repository:** https://github.com/krasi556/DjangoAdvancedExam



## Quick tour for reviewers
1. Register a new account. A welcome email is queued automatically, successful delivery depends on the Mailjet account being active.
2. Open Employees. Browse the available profiles and open one to see its information, skills, rating and current status.
3. Open Skills to add a skill, search by name or filter the list.
4. Leave a review for an employee, then browse, edit or delete reviews. Each review gets an extra generated comment based on its rating.
5. Mark an employee as hired and look for the excuse shown in the employee listing.
6. Sponsor an employee from their profile and watch your membership tier update on your account page.
7. Once your tier is high enough, open the Members area to see the extra permissions it grants.
8. Visit About us for the company's noble mission and Contact us for its very reassuring customer-support promises.
9. Log in as a superuser and check the Django admin to see the three custom groups and their distinct permissions.
10. Log in as a superuser and open Email Logs to inspect welcome-email processing results, including successful attempts and Mailjet errors.

### A friendly disclaimer

This is a project created for the SoftUni Django Advanced Regular Exam. The product copy is intentionally ironic and a satire; the application demonstrates Django models and relationships, custom user models, groups and permissions, forms and validation, class-based views, a REST API, asynchronous task processing, CRUD operations, template inheritance, custom template tags/filters and navigation.

The company may not be entirely trustworthy, but the code is supposed to be...mostly.
### A note from the developer

Had quite a bit of fun building this project over the past few days. Deployment, however, turned out to be a different story.

After running into account issues with AWS, I decided to give Render a try. Getting everything deployed required a few changes to how the application runs,
particularly separating the Django web process from the Celery worker. Honcho eventually solved that part.
Then Mailjet decided to temporarily block my account. The email task processing works, but actual email delivery remains dependent on their support team.
In short: the application is deployed, the worker is running, and the emails may or may not arrive. Apparently, even a 100% human company cannot control its email provider.
