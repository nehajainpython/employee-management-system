[33mcommit d095b711e9d8bcc92def688fc8e48140af9c8549[m[33m ([m[1;36mHEAD[m[33m -> [m[1;32mmain[m[33m)[m
Author: Neha Jain <toneha.jain198612@gmail.com>
Date:   Tue Jul 28 15:40:56 2026 +0100

    Complete Day 5 PostgreSQL and SQLAlchemy setup

 PROJECT_MEMORY.md               |  96 [32m++++++++++++++++++++++++++++++++++++++++[m
 app/core/config.py              |  20 [32m+++++++++[m
 app/database/base.py            |   0
 app/database/database.py        |  10 [32m+++++[m
 app/database/session.py         |   0
 app/models/department.py        |   0
 app/models/employee.py          |   0
 app/models/leave.py             |   0
 app/test_database_connection.py |   8 [32m++++[m
 python practice/text,py.py      |   8 [32m++++[m
 requirements.txt                | Bin [31m1150[m -> [32m1204[m bytes
 test_db.py                      |  13 [32m++++++[m
 12 files changed, 155 insertions(+)
