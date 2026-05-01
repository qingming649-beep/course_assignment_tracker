from csv_reader import read_submissions
from late_checker import mark_late_submissions
from student_stats import calculate_student_stats
from assignment_stats import calculate_assignment_stats
from exporter import print_summary, export_statistics


def main():
    input_file = 'submissions.csv'
    output_file = 'statistics.csv'
    
    submissions = read_submissions(input_file)
    submissions = mark_late_submissions(submissions)
    
    student_stats = calculate_student_stats(submissions)
    assignment_stats = calculate_assignment_stats(submissions)
    
    print_summary(student_stats, assignment_stats)
    export_statistics(output_file, student_stats, assignment_stats)


if __name__ == '__main__':
    main()