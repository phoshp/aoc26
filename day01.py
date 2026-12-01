with open("input/day01.txt") as f:
    lines = [int(x) for x in f.readlines()]
    occur = {}
    for line in lines:
        if line in occur:
            occur[line] += 1
        else:
            occur[line] = 1
    nums = sorted(occur.items(), key=lambda x: x[1], reverse=True)[:3]
    print("Day01P1: ", nums[0][0] * nums[1][0] * nums[2][0])
    nums2 = sorted(occur.items(), key=lambda x: x[1])[:3]
    print("Day01P1: ", nums2[0][0] * nums2[1][0] * nums2[2][0])
