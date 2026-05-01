import csv


def print_summary(student_stats, assignment_stats):
    print("\n========== 学生统计 ==========")
    print(f"{'学号':<10} {'姓名':<8} {'提交次数':<8} {'迟交次数':<8} {'迟交率':<10}")
    print("-" * 50)
    for student_id, stats in sorted(student_stats.items()):
        print(f"{student_id:<10} {stats['name']:<8} {stats['total_submissions']:<10} {stats['late_submissions']:<10} {stats['late_rate']:.2%}")
    
    print("\n========== 作业统计 ==========")
    print(f"{'作业名称':<10} {'总提交人数':<10} {'迟交人数':<10} {'迟交比例':<10}")
    print("-" * 45)
    for assignment_name, stats in sorted(assignment_stats.items()):
        late_ratio = stats['late_count'] / stats['total_count'] if stats['total_count'] > 0 else 0.0
        print(f"{assignment_name:<10} {stats['total_count']:<12} {stats['late_count']:<12} {late_ratio:.2%}")


def export_statistics(output_file, student_stats, assignment_stats):
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        writer.writerow(['========== 学生统计 =========='])
        writer.writerow(['学号', '姓名', '提交次数', '迟交次数', '迟交率'])
        for student_id, stats in sorted(student_stats.items()):
            writer.writerow([
                student_id,
                stats['name'],
                stats['total_submissions'],
                stats['late_submissions'],
                f"{stats['late_rate']:.2%}"
            ])
        
        writer.writerow([])
        writer.writerow(['========== 作业统计 =========='])
        writer.writerow(['作业名称', '总提交人数', '迟交人数', '迟交比例'])
        for assignment_name, stats in sorted(assignment_stats.items()):
            late_ratio = stats['late_count'] / stats['total_count'] if stats['total_count'] > 0 else 0.0
            writer.writerow([
                assignment_name,
                stats['total_count'],
                stats['late_count'],
                f"{late_ratio:.2%}"
            ])
    
    print(f"统计结果已导出到: {output_file}")