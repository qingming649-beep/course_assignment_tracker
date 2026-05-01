def is_late(submit_time, deadline):
    return submit_time > deadline


def mark_late_submissions(submissions):
    for submission in submissions:
        submission['is_late'] = is_late(
            submission['submit_time'],
            submission['deadline']
        )
    return submissions
