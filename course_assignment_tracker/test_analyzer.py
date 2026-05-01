import subprocess
import os
import sys


def print_header(title):
    """打印分隔标题"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_result(label, success, details=""):
    """打印检查结果"""
    if success:
        status = "✓ PASS"
    else:
        status = "✗ FAIL"
    if details:
        print(f"  [{status}] {label} - {details}")
    else:
        print(f"  [{status}] {label}")


def test_main_runs():
    """测试 main.py 能否正常运行"""
    print_header("检查 1: main.py 是否能正常运行")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not script_dir:
        script_dir = '.'
    
    print(f"  运行命令: python main.py")
    print(f"  工作目录: {script_dir}")
    
    result = subprocess.run(
        [sys.executable, 'main.py'],
        capture_output=True,
        text=True,
        cwd=script_dir
    )
    
    print(f"  退出码: {result.returncode}")
    
    if result.returncode == 0:
        print_result("main.py 运行成功", True)
        print(f"  标准输出预览:")
        for line in result.stdout.strip().split('\n')[:5]:
            print(f"    {line}")
        if len(result.stdout.strip().split('\n')) > 5:
            print(f"    ... (更多输出已省略)")
        return True
    else:
        print_result("main.py 运行失败", False)
        print(f"  错误信息:")
        for line in result.stderr.strip().split('\n'):
            print(f"    {line}")
        return False


def test_statistics_file_exists():
    """测试 statistics.csv 是否存在"""
    print_header("检查 2: statistics.csv 是否生成")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not script_dir:
        script_dir = '.'
    
    file_path = os.path.join(script_dir, 'statistics.csv')
    print(f"  检查路径: {file_path}")
    
    if os.path.exists(file_path):
        file_size = os.path.getsize(file_path)
        print_result("statistics.csv 存在", True, f"文件大小: {file_size} 字节")
        return True
    else:
        print_result("statistics.csv 不存在", False)
        return False


def test_student_stats_section():
    """测试 statistics.csv 是否包含学生统计部分"""
    print_header("检查 3: 输出是否包含学生统计")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not script_dir:
        script_dir = '.'
    
    file_path = os.path.join(script_dir, 'statistics.csv')
    
    if not os.path.exists(file_path):
        print_result("学生统计检查跳过", False, "文件不存在")
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print("  搜索关键词: '学生统计'")
    
    if '学生统计' in content:
        print_result("学生统计部分存在", True)
        
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if '学生统计' in line:
                print(f"  位置: 第 {i+1} 行")
                if i + 1 < len(lines):
                    print(f"  下一行内容: {lines[i+1]}")
                break
        return True
    else:
        print_result("学生统计部分不存在", False)
        print(f"  文件内容预览:")
        for line in content.split('\n')[:10]:
            print(f"    {line}")
        return False


def test_assignment_stats_section():
    """测试 statistics.csv 是否包含作业统计部分"""
    print_header("检查 4: 输出是否包含作业统计")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not script_dir:
        script_dir = '.'
    
    file_path = os.path.join(script_dir, 'statistics.csv')
    
    if not os.path.exists(file_path):
        print_result("作业统计检查跳过", False, "文件不存在")
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print("  搜索关键词: '作业统计'")
    
    if '作业统计' in content:
        print_result("作业统计部分存在", True)
        
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if '作业统计' in line:
                print(f"  位置: 第 {i+1} 行")
                if i + 1 < len(lines):
                    print(f"  下一行内容: {lines[i+1]}")
                break
        return True
    else:
        print_result("作业统计部分不存在", False)
        return False


def test_student_data_valid():
    """测试学生统计数据是否有效"""
    print_header("检查 5: 学生统计数据是否有效")
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if not script_dir:
        script_dir = '.'
    
    file_path = os.path.join(script_dir, 'statistics.csv')
    
    if not os.path.exists(file_path):
        print_result("数据有效性检查跳过", False, "文件不存在")
        return False
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    student_header_found = False
    data_rows_found = 0
    
    print("  检查是否包含表头: '学号', '姓名', '提交次数', '迟交次数', '迟交率'")
    
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
            
        if '学生统计' in line:
            student_header_found = True
            print(f"  找到学生统计标记 (第 {i+1} 行)")
        elif student_header_found and '学号' in line and '姓名' in line and '迟交率' in line:
            print(f"  找到学生统计表头 (第 {i+1} 行): {line}")
        elif student_header_found and '作业统计' in line:
            break
        elif student_header_found and line and not line.startswith('='):
            parts = line.split(',')
            if len(parts) >= 3:
                data_rows_found += 1
                print(f"  找到数据行 {data_rows_found} (第 {i+1} 行): {line}")
    
    if data_rows_found > 0:
        print_result(f"学生统计数据有效", True, f"找到 {data_rows_found} 条数据记录")
        return True
    else:
        print_result("学生统计数据无效", False, "未找到数据行")
        return False


def run_all_tests():
    """运行所有测试"""
    print("\n" + "#" * 60)
    print("#" + " " * 58 + "#")
    print("#" + "  课程作业跟踪系统 - 自动化测试验收".ljust(58) + "#")
    print("#" + " " * 58 + "#")
    print("#" * 60)
    print(f"\n开始时间: {os.times()}")
    
    tests = [
        ("main.py 运行测试", test_main_runs),
        ("statistics.csv 存在测试", test_statistics_file_exists),
        ("学生统计部分测试", test_student_stats_section),
        ("作业统计部分测试", test_assignment_stats_section),
        ("学生数据有效性测试", test_student_data_valid),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print_header(f"测试异常: {test_name}")
            print(f"  错误: {e}")
            import traceback
            traceback.print_exc()
            results.append((test_name, False))
    
    print_header("测试结果汇总")
    
    passed = 0
    for test_name, result in results:
        status = "通过" if result else "失败"
        print(f"  {'✓' if result else '✗'} {test_name}: {status}")
        if result:
            passed += 1
    
    print("\n" + "-" * 60)
    print(f"  总计: {passed}/{len(results)} 测试通过")
    print("-" * 60)
    
    if passed == len(results):
        print("\n" + "🎉" * 10)
        print("🎉  所有测试通过！可以正常使用。  🎉")
        print("🎉" * 10)
        return 0
    else:
        print("\n" + "❌" * 10)
        print("❌  部分测试失败，请检查代码。  ❌")
        print("❌" * 10)
        return 1


if __name__ == '__main__':
    exit_code = run_all_tests()
    sys.exit(exit_code)