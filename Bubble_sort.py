def bubble_sort(arr):
    n = len(arr)
    # 外层循环：控制遍历的轮数
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # 交换元素
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


if __name__ == "__main__":
    test_list = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(test_list))
