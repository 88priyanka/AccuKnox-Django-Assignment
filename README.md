# AccuKnox – Django Trainee Technical Assignment

## Project Overview

This repository contains my solution for the AccuKnox Django Trainee Technical Assignment.

The assignment covers two topics:

1. Django Signals
2. Custom Classes in Python

The solutions are implemented within a structured Django project, as required by the assignment.

## Technologies Used

- Python 3.13
- Django 5.2
- SQLite
- Visual Studio Code

## Project Structure

```text
AccuKnox_Django_Assignment/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── demo/
│   ├── management/
│   │   └── commands/
│   │       └── demo_signals.py
│   ├── migrations/
│   ├── models.py
│   ├── signals.py
│   ├── apps.py
│   ├── rectangle.py
│   ├── admin.py
│   ├── tests.py
│   └── views.py
│
├── manage.py
├── .gitignore
└── README.md
```

# Part 1: Django Signals

This section demonstrates the default behavior of Django signals using the `post_save` signal.

### Q1. By default, are Django signals executed synchronously or asynchronously?

**Answer: Synchronously.**

Django signals execute synchronously by default.

When a model is saved, the connected signal receiver executes immediately. The caller waits until the receiver finishes before continuing.

**Implementation:**

- Connected a `post_save` receiver to the `Probe` model.
- Used `time.sleep(2)` to introduce a delay in the receiver.
- Printed messages before and after saving the model.

**Verification:**

The output shows that `Signal finished` appears before `After saving`.

This demonstrates synchronous execution.

### Q2. Do Django signals run in the same thread as the caller?

**Answer: Yes, by default.**

Django signals execute in the same thread as the caller unless different threading behavior is explicitly introduced.

**Implementation:**

- Used `threading.get_ident()` to obtain the caller's thread ID.
- Obtained the receiver's thread ID inside the signal handler.
- Compared both thread IDs.

**Verification:**

Both thread IDs are identical, demonstrating that the receiver runs in the same thread as the caller.

### Q3. By default, do Django signals run in the same database transaction as the caller?

**Answer: Signal receiver database operations participate in the caller's active database transaction when they use the same database connection.**

**Implementation:**

- Used `transaction.atomic()` to create an explicit database transaction.
- Created a `Probe` object inside the transaction.
- The signal receiver created a corresponding `SignalAudit` record.
- Raised a deliberate exception to trigger a rollback.
- Checked both records after rollback.

**Verification:**

Both the `Probe` record and the `SignalAudit` record were rolled back.

This demonstrates that database operations performed by the signal receiver participate in the caller's active transaction.

**Note:** This example demonstrates transaction participation inside an explicit `transaction.atomic()` block. It does not mean that every signal automatically creates or always runs inside a transaction.

# Part 2: Custom Classes in Python

## Topic: Custom Classes in Python

### Assignment Requirements

The task requires creating a `Rectangle` class with the following requirements:

1. An instance of the `Rectangle` class must be initialized with `length: int` and `width: int`.
2. An instance of the `Rectangle` class must support iteration.
3. When iterating over an instance:
   - First, yield the length in the format `{'length': VALUE_OF_LENGTH}`.
   - Next, yield the width in the format `{'width': VALUE_OF_WIDTH}`.

### Implementation

The `Rectangle` class is implemented in `demo/rectangle.py`.

```python
class Rectangle:

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}
```

### Explanation

**1. Constructor (`__init__`)**

The constructor accepts two arguments:

- `length: int`
- `width: int`

These values are stored as instance attributes.

**2. Iterator (`__iter__`)**

The `__iter__()` method makes the Rectangle instance iterable.

It uses `yield` to return two dictionaries in the required order:

- First: `{"length": self.length}`
- Second: `{"width": self.width}`

### Example Usage

```python
from demo.rectangle import Rectangle

rectangle = Rectangle(10, 5)

for item in rectangle:
    print(item)
```

### Expected Output

```text
{'length': 10}
{'width': 5}
```

### Requirement Verification

| Requirement | Implementation | Status |
|---|---|---|
| Initialize length and width | `__init__()` | Completed |
| Support iteration | `__iter__()` | Completed |
| Yield length first | `yield {"length": self.length}` | Completed |
| Yield width second | `yield {"width": self.width}` | Completed |

The implementation satisfies all three requirements specified in the assignment.

# How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/88priyanka/AccuKnox-Django-Assignment.git
cd AccuKnox_Django_Assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Django

```bash
python -m pip install "Django>=5.2,<5.3"
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the Django Signals demonstration

```bash
python manage.py demo_signals
```

### 7. Run the Django system check

```bash
python manage.py check
```

## Verification and Testing

The following checks were successfully performed:

- Django system check completed without errors.
- Database migrations were applied successfully.
- No pending model migrations were detected.
- Synchronous signal execution was verified.
- Signal receiver and caller thread IDs were compared.
- Database transaction rollback behavior was verified.
- Rectangle initialization and iteration were tested.
- The required dictionary output order was verified.

## Conclusion

This project demonstrates an understanding of Django Signals and Python object iteration.

The implementation covers all the requirements of the assignment, with executable examples and verification through terminal output.

**Assignment:** AccuKnox – Django Trainee Technical Assignment  
**Topics:** Django Signals and Custom Classes in Python
