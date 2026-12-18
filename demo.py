"""一个简单的示例小工具：统计文本文件中的行数与字符数。"""

def count_file(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return len(text.splitlines()), len(text)

if __name__ == "__&#8203;main__":
    lines, chars = count_file("sample.txt")
    print(f"行数: {lines}, 字符数: {chars}")
