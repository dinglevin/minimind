"""第一课：张量形状和索引。在项目根目录运行 .venv/bin/python tensor_exercise.py。"""

import torch


# 把它想成 2 条样本，每条 3 个位置，每个位置有 4 个特征。
x = torch.arange(24).reshape(2, 3, 4)
print("原始张量：\n", x)
print("原始形状 [样本数, 位置数, 特征数]：", tuple(x.shape))

print("\n第一条样本 x[0]：\n", x[0])
print("形状：", tuple(x[0].shape))

print("\n每条样本最后一个位置 x[:, -1, :]：\n", x[:, -1, :])
print("形状：", tuple(x[:, -1, :].shape))

print("\n交换位置轴与特征轴 x.transpose(1, 2)：\n", x.transpose(1, 2))
print("形状：", tuple(x.transpose(1, 2).shape))

print("\n动手练习：先预测结果，再在文件末尾添加代码运行验证。")
print("1. 取出第二条样本的第一个位置，预期形状是什么？")
print("2. 取出所有样本的前两个位置，预期形状是什么？")
print("3. 比较 x[0] 和 x[0:1] 的形状，为什么不同？")

# 在这里写你的答案：
