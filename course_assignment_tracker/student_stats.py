from collections import defaultdict


def calculate_student_stats(submissions: list) -> dict:
    """
    计算学生统计数据
    
    Args:
        submissions: 提交记录列表，每个记录包含：
            - student_id: 学号
            - student_name: 学生姓名
            - is_late: 是否迟交
            
    Returns:
        字典，键为学号，值为包含以下字段的字典：
            - name: 学生姓名
            - total_submissions: 总提交次数
            - late_submissions: 迟交次数
            - late_rate: 迟交率 (浮点数)
    """
    student_stats = defaultdict(lambda: {
        'name': '',
        'total_submissions': 0,
        'late_submissions': 0,
        'late_rate': 0.0
    })
    
    for sub in submissions:
        student_id = sub['student_id']
        student_stats[student_id]['name'] = sub['student_name']
        student_stats[student_id]['total_submissions'] += 1
        
        if sub['is_late']:
            student_stats[student_id]['late_submissions'] += 1
    
    for student_id, stats in student_stats.items():
        if stats['total_submissions'] > 0:
            stats['late_rate'] = stats['late_submissions'] / stats['total_submissions']
        else:
            stats['late_rate'] = 0.0
    
    return dict(student_stats)