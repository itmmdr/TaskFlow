# Todo App 📝

A simple command-line task manager built with Python. Tasks are stored in a JSON file, allowing them to persist between program runs.
 
## Features

- Add multiple tasks
- View all tasks
- Remove tasks
- Mark tasks as completed
- Save data in a JSON file
- Input validation and error handling

## Requirements

- Python 3.x

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd todo-app
```

Run the application:

```bash
python todolist.py
```

## Usage

When the program starts:

```text
Open todo app? (yes/no):
```

Type:

```text
yes
```

to launch the application.

## Menu

```text
1. Add task
2. Show tasks
3. Remove task
4. Mark task as done
5. Exit
```

## Task Status

| Symbol | Meaning |
|----------|----------|
| ✓ | Completed |
| ✗ | Pending |

## Project Structure

```text
todo-app/
│
├── todolist.py
├── report.json
└── README.md
```

## Data Format

```json
[
  {
    "task": "Learn Python",
    "done": false
  }
]
```

## Error Handling

The application handles:

- Invalid menu inputs
- Invalid task numbers
- Missing JSON files
- Corrupted JSON files

## Future Improvements

- Edit tasks
- Search tasks
- Task categories
- Due dates
- Statistics dashboard

## License

This project is open-source and available under the MIT License.

---

# برنامه مدیریت کارها 📝

یک برنامه ساده مدیریت کارها (Todo) که با پایتون نوشته شده و در محیط ترمینال اجرا می‌شود. اطلاعات در یک فایل JSON ذخیره می‌شوند تا پس از بستن برنامه از بین نروند.

## ویژگی‌ها

- افزودن چندین کار
- نمایش همه کارها
- حذف کارها
- علامت‌گذاری کارهای انجام‌شده
- ذخیره اطلاعات در فایل JSON
- مدیریت خطاها و اعتبارسنجی ورودی

## پیش‌نیازها

- پایتون نسخه 3 یا بالاتر

## نصب و اجرا

ابتدا مخزن را Clone کنید:

```bash
git clone <repository-url>
```

وارد پوشه پروژه شوید:

```bash
cd todo-app
```

سپس برنامه را اجرا کنید:

```bash
python todolist.py
```

## نحوه استفاده

در شروع برنامه پیام زیر نمایش داده می‌شود:

```text
Open todo app? (yes/no):
```

برای ورود به برنامه عبارت زیر را وارد کنید:

```text
yes
```

## وضعیت کارها

| نماد | معنی |
|-------|-------|
| ✓ | انجام شده |
| ✗ | انجام نشده |

## ساختار پروژه

```text
todo-app/
│
├── todolist.py
├── report.json
└── README.md
```

## مدیریت خطاها

برنامه خطاهای زیر را مدیریت می‌کند:

- وارد کردن گزینه نامعتبر
- وارد کردن شماره کار نامعتبر
- نبودن فایل JSON
- خراب بودن فایل JSON

## قابلیت‌های آینده

- ویرایش کارها
- جستجوی کارها
- دسته‌بندی کارها
- تاریخ سررسید
- بخش آمار و گزارش

## مجوز

این پروژه متن‌باز بوده و تحت مجوز MIT منتشر شده است.
