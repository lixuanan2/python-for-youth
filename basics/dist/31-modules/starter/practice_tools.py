# 【再加一个工具】
# 在 word_tools.py 里再写 count_start(words, ch)：
#   数一数有几个词是 ch 开头的。第 12 课学过，w[0] 是第一个字。
#   practice 里已经写好了用它的一行。
# 提示：改了模块，保存，再点 ⏩。
# ↓ 在下面这段程序上改

def count_long(words, n):
    count = 0
    for w in words:
        if len(w) >= n:
            count += 1
    return count
