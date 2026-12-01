# from eval_set import EVAL_SET
# from answer import answer

# item = EVAL_SET[6]
# print("KEYWORDS:", item["keywords"])
# print("ANSWER:", answer(item["question"]))

from eval_set import EVAL_SET
from answer import answer

for i in [6, 7, 9, 10, 11, 12]:
    item = EVAL_SET[i]
    text = answer(item["question"]).lower()
    missing = [k for k in item["keywords"] if k.lower() not in text]
    print("Q" + str(i + 1), "missing:", missing)