from collections import defaultdict


def calculate_assignment_stats(submissions: list) -> dict:
    """
    计算作业统计数据
    
    Args:
        submissions: 提交记录列表，每个记录包含：
            - assignment_name: 作业名称
            - is_late: 是否迟交
            
    Returns:
        字典，键为作业名称，值为包含以下字段的字典：
            - late_count: 迟交人数
            - total_count: 总提交人数
    """
    assignment_stats = defaultdict(lambda: {
        'late_count': 0,
        'total_count': 0
    })
    
    for sub in submissions:
        assignment_name = sub['assignment_name']
        assignment_stats[assignment_name]['total_count'] += 1
        
        if sub['is_late']:
            assignment_stats[assignment_name]['late_count'] += 1
    
    return dict(assignment_stats)