import os
import subprocess
import sys


def test_run(script_name):
    output_file = 'statistics.csv'
    
    if os.path.exists(output_file):
        os.remove(output_file)
        print(f"  已删除现有 {output_file}")
    
    print(f"  正在运行: python {script_name}")
    result = subprocess.run(
        [sys.executable, script_name],
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.abspath(__file__))
    )
    
    if result.returncode != 0:
        print(f"  ❌ 运行失败！错误信息：")
        print(result.stderr)
        return False
    
    if not os.path.exists(output_file):
        print(f"  ❌ 未生成 {output_file} 文件")
        return False
    
    print(f"  ✅ 成功生成 {output_file}")
    
    with open(output_file, 'r', encoding='utf-8') as f:
        content = f.read()
        if '学生统计' in content and '作业统计' in content:
            print(f"  ✅ 输出文件内容正确")
        else:
            print(f"  ⚠️  输出文件内容可能不完整")
    
    return True


def main():
    print("=" * 60)
    print("兼容性测试：验证两种运行方式")
    print("=" * 60)
    
    scripts = ['main.py', 'assignment_tracker.py']
    all_passed = True
    
    for script in scripts:
        print(f"\n测试 {script}:")
        print("-" * 40)
        success = test_run(script)
        if not success:
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ 所有测试通过！两种运行方式均兼容")
    else:
        print("❌ 部分测试失败")
    print("=" * 60)
    
    return all_passed


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
