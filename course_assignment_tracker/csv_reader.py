import csv
from datetime import datetime


def read_submissions(input_file):
    submissions = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            submission = {
                'student_name': row['学生姓名'],
                'student_id': row['学号'],
                'assignment_name': row['作业名称'],
                'submit_time': datetime.strptime(row['提交时间'], '%Y-%m-%d %H:%M'),
                'deadline': datetime.strptime(row['截止时间'], '%Y-%m-%d %H:%M')
            }
            submissions.append(submission)
    return submissions
