import pandas as pd
import os

# Create dataframes
users_csv = """user_id,name,email,age,country
1,Alice Johnson,alice@example.com,24,USA
2,Bob Smith,bob@example.com,30,Canada
3,Charlie Kim,charlie@example.com,28,Korea
4,Diana Patel,diana@example.com,35,India
5,Edward Lee,edward@example.com,41,UK
6,Fatima Zahra,fatima@example.com,22,UAE
7,George Brown,george@example.com,33,USA
8,Hannah Davis,hannah@example.com,26,Germany
9,Ivan Petrov,ivan@example.com,29,Russia
10,Jenna Wilson,jenna@example.com,31,Australia
11,Kevin Park,kevin@example.com,27,Korea
12,Linda Green,linda@example.com,38,USA
13,Marco Silva,marco@example.com,25,Brazil
14,Nina Lopez,nina@example.com,34,Spain
15,Omar Hassan,omar@example.com,40,Egypt
16,Paula Schmidt,paula@example.com,23,Germany
17,Quincy Adams,quincy@example.com,36,USA
18,Rachel Chen,rachel@example.com,32,China
19,Sam Torres,sam@example.com,28,Mexico
20,Tina Morgan,tina@example.com,37,Canada
"""

events_csv = """event_id,event_name,category,event_date
1,Login Activity,System,2024-01-10
2,File Upload,Productivity,2024-01-12
3,Report Generation,Analytics,2024-01-14
4,Comment Posted,Social,2024-01-16
5,Password Change,Security,2024-01-18
6,Data Export,Analytics,2024-01-20
7,Image Upload,Media,2024-01-22
8,Video Playback,Media,2024-01-25
9,Account Deletion,Security,2024-01-28
10,Profile Update,Social,2024-01-30
"""

activity_logs_csv = """log_id,user_id,event_id,activity_type,timestamp,duration
1,1,1,login,2024-02-01 09:00:10,5
2,2,2,upload,2024-02-01 09:05:12,12
3,3,3,generate,2024-02-01 09:07:45,20
4,4,4,comment,2024-02-01 09:10:11,8
5,5,5,security,2024-02-01 09:15:03,3
6,6,6,export,2024-02-01 09:18:25,15
7,7,7,upload,2024-02-01 09:21:40,18
8,8,8,play,2024-02-01 09:22:55,25
9,9,9,delete,2024-02-01 09:25:30,4
10,10,10,update,2024-02-01 09:28:19,7
11,11,1,login,2024-02-02 10:00:10,6
12,12,2,upload,2024-02-02 10:05:22,10
13,13,3,generate,2024-02-02 10:08:40,19
14,14,4,comment,2024-02-02 10:09:50,9
15,15,5,security,2024-02-02 10:12:14,2
16,16,6,export,2024-02-02 10:14:35,14
17,17,7,upload,2024-02-02 10:16:18,17
18,18,8,play,2024-02-02 10:18:59,21
19,19,9,delete,2024-02-02 10:20:40,5
20,20,10,update,2024-02-02 10:22:12,6
21,1,2,upload,2024-02-03 11:00:10,11
22,2,3,generate,2024-02-03 11:02:14,16
23,3,4,comment,2024-02-03 11:04:41,7
24,4,5,security,2024-02-03 11:07:25,3
25,5,6,export,2024-02-03 11:10:54,20
26,6,7,upload,2024-02-03 11:12:33,22
27,7,8,play,2024-02-03 11:14:29,29
28,8,9,delete,2024-02-03 11:15:47,4
29,9,10,update,2024-02-03 11:17:50,8
30,10,1,login,2024-02-03 11:20:33,7
31,11,2,upload,2024-02-04 12:00:12,13
32,12,3,generate,2024-02-04 12:03:20,17
33,13,4,comment,2024-02-04 12:05:41,9
34,14,5,security,2024-02-04 12:07:19,2
35,15,6,export,2024-02-04 12:09:55,18
36,16,7,upload,2024-02-04 12:11:22,16
37,17,8,play,2024-02-04 12:14:11,27
38,18,9,delete,2024-02-04 12:15:32,6
39,19,10,update,2024-02-04 12:17:45,9
40,20,1,login,2024-02-04 12:19:18,8
41,3,7,upload,2024-02-05 13:00:10,15
42,5,8,play,2024-02-05 13:03:42,24
43,7,9,delete,2024-02-05 13:04:55,4
44,9,2,upload,2024-02-05 13:06:27,12
45,11,3,generate,2024-02-05 13:09:01,18
46,13,6,export,2024-02-05 13:10:44,14
47,15,7,upload,2024-02-05 13:13:29,20
48,17,10,update,2024-02-05 13:15:41,7
49,19,1,login,2024-02-05 13:17:53,6
50,20,4,comment,2024-02-05 13:20:18,10
"""

# Save CSV files
os.makedirs("/Users/adityasingh/Google-mock-internship-phase-2/task-2/data", exist_ok=True)
with open("/Users/adityasingh/Google-mock-internship-phase-2/task-2/data/users.csv", "w") as f:
    f.write(users_csv)
with open("/Users/adityasingh/Google-mock-internship-phase-2/task-2/data/events.csv", "w") as f:
    f.write(events_csv)
with open("/Users/adityasingh/Google-mock-internship-phase-2/task-2/data/activity_logs.csv", "w") as f:
    f.write(activity_logs_csv)