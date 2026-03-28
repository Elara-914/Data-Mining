import numpy as np

# 生成一个等差数列
def generate_arithmetic_sequence(start, end, step):
    sequence = []
    for i in range(start, end, step):
        sequence.append(i)
    return sequence
# Example
sequence = generate_arithmetic_sequence(1, 12, 2)
print(sequence)

# 放入数组中输出
array_sequence = np.array(sequence)
print(array_sequence)