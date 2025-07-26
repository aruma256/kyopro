S = input()

tmp_ans = None

for i, c in enumerate(S, start=1):
    if c != "#":
        continue
    if tmp_ans is None:
        tmp_ans = i
    else:
        print(tmp_ans, i, sep=",")
        tmp_ans = None
